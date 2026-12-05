 const btn = document.getElementById("predictBtn");
const result = document.getElementById("result");
const recommendationEl = document.getElementById("recommendation");
const pathEl = document.getElementById("path");

function pathItemHTML(step) {
  if (step.fallback) {
    return `<div class="path-item"><div class="label">Fallback</div><div class="value">${step.fallback}</div></div>`;
  }
  return `<div class="path-item"><div class="label">${step.feature}</div><div class="value">${step.value}</div></div>`;
}

btn.addEventListener("click", async () => {
  const payload = {
    Outlook: document.getElementById("outlook").value,
    Temperature: document.getElementById("temperature").value,
    Humidity: document.getElementById("humidity").value,
    Wind: document.getElementById("wind").value
  };

  result.textContent = "Predicting…";
  recommendationEl.textContent = "";
  pathEl.innerHTML = "";

  try {
    const res = await fetch("http://localhost:5000/predict", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload)
    });
    const data = await res.json();

    if (data.error) {
      result.textContent = `Error: ${data.error}`;
      return;
    }

    result.textContent = `Prediction: ${data.prediction}`;

    // Recommendation message
    if (data.prediction === "Yes") {
      recommendationEl.textContent = "☀️ You can go out and enjoy the day!";
    } else {
      recommendationEl.textContent = "📚 Better stay inside, maybe read a book.";
    }

    // Decision path rendering
    pathEl.innerHTML = (data.path || []).map(pathItemHTML).join("");
  } catch (e) {
    result.textContent = "Error: could not get prediction.";
  }
});