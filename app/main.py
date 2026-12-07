"""
PhishGuard – FastAPI application entrypoint.
"""

import logging
import re
from contextlib import asynccontextmanager
from email import policy
from email.parser import BytesParser

from fastapi import FastAPI, File, Form, UploadFile
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.config import get_settings

logger = logging.getLogger("phishguard")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup / shutdown events."""
    settings = get_settings()
    logging.basicConfig(
        level=getattr(logging, settings.log_level.upper(), logging.INFO),
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    )
    logger.info("%s starting up (debug=%s)", settings.app_name, settings.debug)
    yield
    logger.info("%s shutting down", settings.app_name)


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(
        title=settings.app_name,
        description="Professional phishing email analyzer for SOC Analyst workflows",
        version="0.1.0",
        lifespan=lifespan,
        docs_url="/api/docs" if settings.debug else None,
        redoc_url="/api/redoc" if settings.debug else None,
    )

    # Mount static files (frontend)
    try:
        app.mount("/static", StaticFiles(directory="frontend/static"), name="static")
    except RuntimeError:
        # Directory may not exist yet during early development
        pass

    @app.get("/", include_in_schema=False)
    async def root():
        """Serve the frontend."""
        return FileResponse("frontend/index.html")

    @app.get("/health")
    async def health():
        """Simple health check for monitoring."""
        return {
            "status": "ok",
            "service": settings.app_name,
            "version": "0.1.0",
        }

    @app.post("/analyze")
    async def analyze_email(
        file: UploadFile | None = File(default=None),
        raw_content: str = Form(default=""),
    ):
        if file is not None and file.filename:
            raw_bytes = await file.read()
        elif raw_content.strip():
            raw_bytes = raw_content.encode("utf-8", errors="replace")
        else:
            return {"error": "Provide an .eml file or paste raw email content."}

        msg = BytesParser(policy=policy.default).parsebytes(raw_bytes)
        headers = {
            "from": msg.get("From", ""),
            "reply_to": msg.get("Reply-To", ""),
            "return_path": msg.get("Return-Path", ""),
            "subject": msg.get("Subject", ""),
            "date": msg.get("Date", ""),
        }

        body_parts = []
        if msg.is_multipart():
            for part in msg.walk():
                if part.get_content_maintype() == "text":
                    try:
                        body_parts.append(part.get_content())
                    except Exception:
                        pass
        elif msg.get_content_maintype() == "text":
            try:
                body_parts.append(msg.get_content())
            except Exception:
                pass

        combined_text = "\n".join(str(p) for p in body_parts)
        urls = sorted(set(re.findall(r"https?://[^\s<>\"')]+", combined_text)))

        reply_mismatch = bool(
            headers["reply_to"]
            and headers["from"]
            and headers["reply_to"].strip().lower() != headers["from"].strip().lower()
        )

        return {
            "filename": file.filename if file and file.filename else "pasted_content",
            "headers": headers,
            "reply_to_mismatch": reply_mismatch,
            "urls_found": urls,
            "url_count": len(urls),
        }

    return app


app = create_app()
