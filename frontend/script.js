
const form = document.getElementById("resumeForm");
const result = document.getElementById("result");

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const resume = document.getElementById("resume").files[0];
    const jobDescription = document.getElementById("jobDescription").value;

    if (!resume) {
        result.innerHTML = "Please upload your PDF resume.";
        return;
    }

    const formData = new FormData();
    formData.append("resume", resume);
    formData.append("job_description", jobDescription);

    result.innerHTML = "Analyzing your resume...";

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/analyze",
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        if (!response.ok || data.error) {
            throw new Error(data.error || "Analysis failed");
        }

        result.innerHTML = `
            <h3>Analysis Results</h3>
            <h2>Match Score: ${data.score}%</h2>
            <p><b>Detected Skills:</b> ${data.skills.join(", ") || "None"}</p>
            <p><b>Matched Skills:</b> ${data.matched_skills.join(", ") || "None"}</p>
            <p><b>Missing Skills:</b> ${data.missing_skills.join(", ") || "None"}</p>
            <p><b>Suggestion:</b> ${data.suggestion}</p>
        `;

    } catch (error) {
        result.innerHTML = "Error: " + error.message;
    }
});

const loadHistoryButton = document.getElementById("loadHistory");
const historyList = document.getElementById("historyList");

loadHistoryButton.addEventListener("click", async function () {
    historyList.textContent = "Loading history...";

    try {
        const response = await fetch("http://127.0.0.1:8000/history");

        if (!response.ok) {
            throw new Error("Unable to load history");
        }

        const data = await response.json();

        historyList.replaceChildren();

        if (data.length === 0) {
            historyList.textContent = "No analysis history found.";
            return;
        }

        const table = document.createElement("table");
        const header = table.insertRow();

        ["Resume Name", "Match Score", "Matched Skills", "Missing Skills"]
            .forEach(function (heading) {
                const th = document.createElement("th");
                th.textContent = heading;
                header.appendChild(th);
            });

        data.forEach(function (item) {
            const row = table.insertRow();

            [
                item.resume_name,
                item.match_score + "%",
                item.matched_skills,
                item.missing_skills
            ].forEach(function (value) {
                const cell = row.insertCell();
                cell.textContent = value;
            });
        });

        historyList.appendChild(table);

    } catch (error) {
        historyList.textContent = "Error: " + error.message;
    }
});
