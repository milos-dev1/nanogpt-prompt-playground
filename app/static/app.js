const runButton = document.querySelector("#run");
const temperature = document.querySelector("#temperature");
const temperatureValue = document.querySelector("#temperature-value");

temperature.addEventListener("input", () => {
  temperatureValue.textContent = temperature.value;
});

runButton.addEventListener("click", async () => {
  const prompt = document.querySelector("#prompt").value.trim();
  const status = document.querySelector("#status");
  const answer = document.querySelector("#answer");
  const usage = document.querySelector("#usage");
  if (!prompt) {
    status.textContent = "Please enter a user prompt first.";
    return;
  }

  runButton.disabled = true;
  status.textContent = "Waiting for NanoGPT...";
  answer.textContent = "";
  usage.textContent = "";
  try {
    const response = await fetch("/api/complete", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        system_prompt: document.querySelector("#system").value,
        user_prompt: prompt,
        temperature: Number(temperature.value),
        max_tokens: Number(document.querySelector("#max-tokens").value)
      })
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "The request failed.");
    answer.textContent = data.answer;
    usage.textContent = "Model: " + data.model +
      " · Input tokens: " + (data.prompt_tokens ?? "not reported") +
      " · Output tokens: " + (data.completion_tokens ?? "not reported");
    status.textContent = "Completed.";
  } catch (error) {
    status.textContent = error.message;
  } finally {
    runButton.disabled = false;
  }
});
