const reportText = document.querySelector("#reportText");
const analyzeButton = document.querySelector("#analyzeButton");
const statusBox = document.querySelector("#status");
const resultsBox = document.querySelector("#results");

analyzeButton.addEventListener("click", async () => {
  statusBox.textContent = "Analyzing...";
  resultsBox.textContent = "";

  try {
    const response = await fetch("http://127.0.0.1:8000/analyze-text", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ text: reportText.value }),
    });

    if (!response.ok) {
      throw new Error(`API returned ${response.status}`);
    }

    const data = await response.json();
    statusBox.textContent = `Classification: ${data.analysis.classification}`;
    resultsBox.textContent = JSON.stringify(
      {
        summary: data.analysis.summary,
        severity_score: data.analysis.severity_score,
        key_findings: data.analysis.key_findings,
        entities: data.entities,
      },
      null,
      2,
    );
  } catch (error) {
    statusBox.textContent = "Could not reach the API. Make sure uvicorn is running.";
    resultsBox.textContent = String(error);
  }
});
