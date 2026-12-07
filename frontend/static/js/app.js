/**
 * PhishGuard frontend – tab switching + analysis submission.
 */

document.addEventListener("DOMContentLoaded", () => {
    // Tab switching
    const tabs = document.querySelectorAll(".tab");
    const panels = {
        upload: document.getElementById("upload-panel"),
        paste: document.getElementById("paste-panel"),
    };

    tabs.forEach((tab) => {
        tab.addEventListener("click", () => {
            tabs.forEach((t) => t.classList.remove("active"));
            tab.classList.add("active");

            const target = tab.dataset.tab;
            Object.keys(panels).forEach((key) => {
                panels[key].classList.toggle("active", key === target);
            });
        });
    });

    const uploadForm = document.getElementById("upload-form");
    const pasteForm = document.getElementById("paste-form");
    const resultsSection = document.getElementById("results");

    function renderResult(data) {
        let output = document.getElementById("analysis-result");
        if (!output) {
            output = document.createElement("pre");
            output.id = "analysis-result";
            output.style.marginTop = "1rem";
            output.style.padding = "1rem";
            output.style.whiteSpace = "pre-wrap";
            output.style.overflowX = "auto";
            (pasteForm?.parentElement || document.body).appendChild(output);
        }
        output.textContent = JSON.stringify(data, null, 2);

        // Show the results section
        if (resultsSection) {
            resultsSection.classList.remove("hidden");
        }
    }

    async function submitAnalysis(formData) {
        try {
            const res = await fetch("/analyze", { method: "POST", body: formData });
            const data = await res.json();
            renderResult(data);
        } catch (err) {
            renderResult({ error: String(err) });
        }
    }

    if (uploadForm) {
        uploadForm.addEventListener("submit", (e) => {
            e.preventDefault();
            const fd = new FormData(uploadForm);
            submitAnalysis(fd);
        });
    }

    if (pasteForm) {
        pasteForm.addEventListener("submit", (e) => {
            e.preventDefault();
            const fd = new FormData(pasteForm);
            submitAnalysis(fd);
        });
    }
});
