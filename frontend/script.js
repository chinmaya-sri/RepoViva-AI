
// ======================================
// REPOVIVA AI - MAIN JAVASCRIPT
// ZIP UPLOAD + GITHUB REPOSITORY ANALYSIS
// ======================================

document.addEventListener("DOMContentLoaded", function () {

    // Get HTML elements
    const analyzeBtn = document.getElementById("analyzeBtn");
    const githubAnalyzeBtn = document.getElementById("githubAnalyzeBtn");
    const projectFile = document.getElementById("projectFile");
    const githubUrl = document.getElementById("githubUrl");
    const statusText = document.getElementById("status");
    const results = document.getElementById("results");

    // Check whether required HTML elements exist
    if (
        !analyzeBtn ||
        !githubAnalyzeBtn ||
        !projectFile ||
        !githubUrl ||
        !statusText ||
        !results
    ) {
        console.error("RepoViva AI: One or more HTML elements are missing.");
        return;
    }

    // ======================================
    // HTML ESCAPE FUNCTION
    // ======================================

    function escapeHTML(value) {
        return String(value ?? "").replace(/[&<>"']/g, character => ({
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#039;"
        })[character]);
    }

    // ======================================
    // GET PROJECT NAME
    // ======================================

    function getProjectName(data) {

        if (
            data.project_name &&
            data.project_name !== "Uploaded Project"
        ) {
            return data.project_name;
        }

        if (data.repository_url) {
            const cleanUrl = data.repository_url.replace(/\/+$/, "");
            const repositoryName = cleanUrl.split("/").pop();

            return repositoryName.replace(/\.git$/, "");
        }

        return "Uploaded Project";
    }

    // ======================================
    // COMMON ANALYSIS DISPLAY FUNCTION
    // ======================================

    function displayAnalysis(data) {

        const projectName = getProjectName(data);

        const languages = Object.entries(data.languages_detected || {})
            .map(([name, count]) => `
                <div class="result-item">
                    <strong>${escapeHTML(name)}</strong>
                    <p>${escapeHTML(count)} file(s)</p>
                </div>
            `).join("");

        const files = (data.source_files || [])
            .map(file => `<li>${escapeHTML(file)}</li>`)
            .join("");

        const codeEvidence = (data.code_evidence || [])
            .map(item => `
                <div class="result-item">
                    <h4>📄 ${escapeHTML(item.file)}</h4>
                    <p><strong>Functions:</strong> ${(item.functions || []).map(escapeHTML).join(", ") || "None"}</p>
                    <p><strong>Classes:</strong> ${(item.classes || []).map(escapeHTML).join(", ") || "None"}</p>
                    <p><strong>Libraries:</strong> ${(item.libraries || []).map(escapeHTML).join(", ") || "None"}</p>
                    <p><strong>Inspection:</strong> ${escapeHTML(item.inspection_status)}</p>
                </div>
            `).join("");

        const skillList = data.skill_evidence || [];

        const skills = skillList.map(skill => `
            <div class="result-item">
                <h4>✓ ${escapeHTML(skill.skill)}</h4>
                <p>${escapeHTML(skill.category)}</p>
                <p>${escapeHTML(skill.reason)}</p>
                <small>Evidence: ${(skill.evidence || []).map(escapeHTML).join(", ")}</small>
            </div>
        `).join("");

        const vivaList = data.viva_assessment?.questions || [];

        const questions = vivaList.map((item, index) => `
            <div class="result-item">
                <h4>Question ${index + 1}</h4>
                <p>${escapeHTML(item.question)}</p>
                <small>Topic: ${escapeHTML(item.topic)}</small>
                <p>Evidence: ${escapeHTML(item.evidence)}</p>
            </div>
        `).join("");

        const taskList = data.practical_assessment?.tasks || [];

        const tasks = taskList.map(task => `
            <div class="result-item">
                <h4>${escapeHTML(task.task_id)}. ${escapeHTML(task.title)}</h4>
                <p>${escapeHTML(task.description)}</p>
                <p><strong>Topic:</strong> ${escapeHTML(task.topic)}</p>
                <p><strong>Difficulty:</strong> ${escapeHTML(task.difficulty)}</p>
                <small>Expected output: ${escapeHTML(task.expected_output)}</small>
            </div>
        `).join("");

        results.innerHTML = `
            <div class="result-card dashboard-report">

                <div class="report-header">
                    <p class="report-label">REPOSITORY ANALYSIS</p>

                    <h2>🎯 RepoViva AI Analysis Report</h2>

                    <span class="analysis-status">
                        ✓ Analysis Completed
                    </span>

                    <p>Project: ${escapeHTML(projectName)}</p>

                    ${data.repository_url ? `
                        <p>GitHub: ${escapeHTML(data.repository_url)}</p>
                    ` : ""}
                </div>

                <div class="download-section">
                    <button onclick="downloadReport()" class="download-btn">
                        ⬇ Download Analysis Report
                    </button>
                </div>

                <div class="summary-grid">

                    <div class="summary-card">
                        <span>📁</span>
                        <h3>${Number(data.total_source_files) || 0}</h3>
                        <p>Source Files</p>
                    </div>

                    <div class="summary-card">
                        <span>🏆</span>
                        <h3>${skillList.length}</h3>
                        <p>Skill Indicators</p>
                    </div>

                    <div class="summary-card">
                        <span>🎤</span>
                        <h3>${vivaList.length}</h3>
                        <p>Viva Questions</p>
                    </div>

                    <div class="summary-card">
                        <span>🧩</span>
                        <h3>${taskList.length}</h3>
                        <p>Practical Tasks</p>
                    </div>

                </div>

                <section class="report-section">
                    <h3>💻 Languages Detected</h3>

                    <div class="report-grid">
                        ${languages || "<p>No languages detected.</p>"}
                    </div>
                </section>

                <section class="report-section">
                    <h3>📂 Source Files</h3>

                    <ul class="source-file-list">
                        ${files || "<li>No files found.</li>"}
                    </ul>
                </section>

                <section class="report-section">
                    <h3>🔍 Code Evidence</h3>

                    <div class="report-grid">
                        ${codeEvidence || "<p>No code evidence available.</p>"}
                    </div>
                </section>

                <section class="report-section">
                    <h3>🏆 SkillProof Intelligence</h3>

                    <p>${skillList.length} skill indicators detected.</p>

                    <div class="report-grid">
                        ${skills || "<p>No skills detected.</p>"}
                    </div>
                </section>

                <section class="report-section">
                    <h3>🎤 Technical Viva Assessment</h3>

                    <p>Total Questions: ${vivaList.length}</p>

                    <div class="report-grid">
                        ${questions || "<p>No questions generated.</p>"}
                    </div>
                </section>

                <section class="report-section">
                    <h3>🧩 Practical Assessment</h3>

                    <p>Total Tasks: ${taskList.length}</p>

                    <div class="report-grid">
                        ${tasks || "<p>No practical tasks generated.</p>"}
                    </div>
                </section>

                <div class="report-disclaimer">
                    <strong>Note:</strong> Skill indicators and assessments
                    are rule-based preliminary results, not formal certification.
                </div>

            </div>
        `;
    }

    // ======================================
    // COMMON REQUEST FUNCTION
    // ======================================

    async function sendAnalysisRequest(url, options, successMessage) {

        results.innerHTML = "";
        statusText.textContent = "Analyzing your repository...";

        analyzeBtn.disabled = true;
        githubAnalyzeBtn.disabled = true;

        const oldZipText = analyzeBtn.textContent;
        const oldGithubText = githubAnalyzeBtn.textContent;

        analyzeBtn.textContent = "Analyzing...";
        githubAnalyzeBtn.textContent = "Analyzing...";

        try {

            const response = await fetch(url, options);

            let data;

            try {
                data = await response.json();
            } catch {
                throw new Error("The server returned an invalid response.");
            }

            if (!response.ok) {
                throw new Error(
                    data.detail || "Repository analysis failed."
                );
            }

            displayAnalysis(data);

            statusText.textContent = successMessage;

        } catch (error) {

            console.error("RepoViva AI Error:", error);

            statusText.textContent = "Error: " + error.message;

        } finally {

            analyzeBtn.disabled = false;
            githubAnalyzeBtn.disabled = false;

            analyzeBtn.textContent = oldZipText;
            githubAnalyzeBtn.textContent = oldGithubText;

        }
    }

    // ======================================
    // ZIP REPOSITORY ANALYSIS
    // ======================================

    analyzeBtn.addEventListener("click", async function () {

        const file = projectFile.files[0];

        if (!file) {
            statusText.textContent = "Please select a ZIP file first.";
            return;
        }

        if (!file.name.toLowerCase().endsWith(".zip")) {
            statusText.textContent = "Only ZIP files are supported.";
            return;
        }

        const formData = new FormData();

        formData.append("file", file);

        await sendAnalysisRequest(
            "https://repoviva-ai-backend.onrender.com/repository/analyze",
            {
                method: "POST",
                body: formData
            },
            "✓ ZIP repository analysis completed!"
        );

    });

    // ======================================
    // GITHUB REPOSITORY ANALYSIS
    // ======================================

    githubAnalyzeBtn.addEventListener("click", async function () {

        const url = githubUrl.value.trim();

        if (!url) {
            statusText.textContent = "Please enter a GitHub repository URL.";
            return;
        }

        const cleanUrl = url
            .replace(/\.git\/?$/, "")
            .replace(/\/$/, "");

        const githubPattern =
            /^https:\/\/github\.com\/[A-Za-z0-9_.-]+\/[A-Za-z0-9_.-]+$/;

        if (!githubPattern.test(cleanUrl)) {
            statusText.textContent =
                "Please enter a valid GitHub repository URL.";
            return;
        }

        await sendAnalysisRequest(
            "https://repoviva-ai-backend.onrender.com/repository/analyze-github",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    repository_url: cleanUrl
                })
            },
            "✓ GitHub repository analysis completed!"
        );

    });

    // ======================================
    // DOWNLOAD ANALYSIS REPORT
    // ======================================

    window.downloadReport = function () {

        const report = document.querySelector(".dashboard-report");

        if (!report) {
            alert("Please analyze a repository first.");
            return;
        }

        const reportText = report.innerText;

        const blob = new Blob([reportText], {
            type: "text/plain;charset=utf-8"
        });

        const downloadUrl = URL.createObjectURL(blob);

        const link = document.createElement("a");

        link.href = downloadUrl;
        link.download = "RepoViva_AI_Analysis_Report.txt";

        document.body.appendChild(link);

        link.click();

        link.remove();

        setTimeout(() => {
            URL.revokeObjectURL(downloadUrl);
        }, 1000);
    };

    console.log("RepoViva AI JavaScript loaded successfully.");

});
