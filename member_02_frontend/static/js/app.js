"use strict";

const predictionForm = document.getElementById("predictionForm");
const resultBox = document.getElementById("result");

predictionForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const submitButton = predictionForm.querySelector("button[type='submit']");
  submitButton.disabled = true;
  submitButton.textContent = "Predicting...";
  resultBox.classList.remove("hidden");
  document.getElementById("price").textContent = "Please wait...";
  document.getElementById("resultNote").textContent = "";

  const payload = {
    brand: document.getElementById("company").value,
    product_type: document.getElementById("type").value,
    processor: document.getElementById("cpu").value,
    ram_gb: Number.parseInt(document.getElementById("ram").value, 10),
    storage: document.getElementById("memory").value,
    screen_size: Number.parseFloat(document.getElementById("inches").value),
    graphics: document.getElementById("gpu").value,
    operating_system: document.getElementById("os").value,
    weight_kg: Number.parseFloat(document.getElementById("weight").value),
    resolution: document.getElementById("resolution").value
  };

  try {
    const response = await fetch("/api/predict-price", {
      method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Prediction failed.");
    document.getElementById("price").textContent =
      "₹ " + Number(data.predicted_price).toLocaleString("en-IN", {maximumFractionDigits: 0});
    document.getElementById("resultNote").textContent = data.notice;
  } catch (error) {
    document.getElementById("price").textContent = "Unable to predict";
    document.getElementById("resultNote").textContent = error.message;
  } finally {
    submitButton.disabled = false;
    submitButton.textContent = "✨ Predict Laptop Price";
    resultBox.scrollIntoView({behavior: "smooth", block: "center"});
  }
});

document.getElementById("recommendForm").addEventListener("submit", async (event) => {
  event.preventDefault();
  const target = document.getElementById("recommendResults");
  target.classList.remove("hidden");
  target.textContent = "Finding suitable laptops...";
  const payload = {
    budget: Number(document.getElementById("budget").value),
    brand: document.getElementById("recBrand").value || null,
    min_ram_gb: document.getElementById("recRam").value ? Number(document.getElementById("recRam").value) : null,
    storage: document.getElementById("recStorage").value || null
  };
  try {
    const response = await fetch("/api/recommend", {
      method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Recommendation request failed.");
    if (!data.recommendations.length) {
      target.textContent = "No matching laptops found. Try increasing your budget or relaxing a filter.";
      return;
    }
    target.innerHTML = "<h3>Recommended Laptops</h3>" + data.recommendations.map(item =>
      `<div style="background:white;margin:12px 0;padding:16px;border-radius:8px;text-align:left">
        <strong>${escapeHtml(item.name)}</strong> — ${escapeHtml(item.brand)}
        <p>₹ ${Number(item.price).toLocaleString("en-IN")} · ${escapeHtml(item.ram)} RAM · ${escapeHtml(item.storage)} · ${escapeHtml(item.processor)}</p>
      </div>`
    ).join("");
  } catch (error) {
    target.textContent = error.message;
  }
});

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, (char) => ({
    "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"
  })[char]);
}
