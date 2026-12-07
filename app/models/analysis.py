"""
Pydantic models for analysis results.
These will be expanded as we implement each detection module.
"""

from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class RiskLevel(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class FindingSeverity(str, Enum):
    INFO = "Info"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class FindingStatus(str, Enum):
    CONFIRMED = "Confirmed"
    SUSPICIOUS = "Suspicious"
    UNKNOWN = "Unknown"


class Finding(BaseModel):
    """Single investigation finding."""
    title: str
    status: FindingStatus
    severity: FindingSeverity
    description: str
    evidence: Optional[str] = None
    recommendation: Optional[str] = None


class AnalysisResult(BaseModel):
    """Full analysis response returned to the frontend / API consumer."""
    risk_level: RiskLevel
    risk_score: int = Field(ge=0, le=100, description="0-100 numeric score")
    summary: str
    findings: list[Finding] = []
    headers_summary: dict = {}
    urls: list[dict] = []
    attachments: list[dict] = []
    authentication: dict = {}
    metadata: dict = {}
