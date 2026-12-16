const $ = (selector) => document.querySelector(selector);
const runButton = $("#run");
const compareButton = $("#compare");
const evaluateButton = $("#evaluate");
const temperature = $("#temperature");
const template = $("#template");

temperature.addEventListener("input", () => {
  $("#temperature-value").textContent = temperature.value;
});

template.addEventListener("change", () => {
  const mode = template.value;
  $("#examples").hidden = mode === "zero";
  $("#second-example").hidden = mode !== "few";
  $("#template-help").textContent = {
    zero: "Give the model instructions and a task, but no examples.",
    one: "Provide one input/output example to demonstrate the pattern.",
    few: "Provide two examples so the model can infer the pattern."
  }[mode];
});

function selectedExamples() {
  if (template.value === "zero") return [];
  const examples = [{
    input: $("#example-input-1").value,
    output: $("#example-output-1").value
  }];
  if (template.value === "few") {
    examples.push({
      input: $("#example-input-2").value,
      output: $("#example-output-2").value
    });
  }
  return examples;
}

function commonSettings() {
  return {
    temperature: Number(temperature.value),
    max_tokens: Number($("#max-tokens").value)
  };
}

async function postJson(url, body) {
  const response = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body)
  });
  const data = await response.json();
  if (!response.ok) throw new Error(data.detail || "The request failed.");
  return data;
}

function showUsage(target, result) {
  $(target).textContent = "Model: " + result.model +
    " · Input tokens: " + (result.prompt_tokens ?? "not reported") +
    " · Output tokens: " + (result.completion_tokens ?? "not reported");
}

runButton.addEventListener("click", async () => {
  const prompt = $("#prompt").value.trim();
  if (!prompt) { $("#status").textContent = "Please enter a user prompt first."; return; }
  runButton.disabled = true;
  $("#status").textContent = "Waiting for NanoGPT...";
  $("#answer").textContent = "";
  $("#usage").textContent = "";
  try {
    const data = await postJson("/api/complete", {
      system_prompt: $("#system").value,
      user_prompt: prompt,
      examples: selectedExamples(),
      ...commonSettings()
    });
    $("#answer").textContent = data.answer;
    showUsage("#usage", data);
    $("#status").textContent = "Completed.";
  } catch (error) { $("#status").textContent = error.message; }
  finally { runButton.disabled = false; }
});

compareButton.addEventListener("click", async () => {
  const prompt = $("#prompt").value.trim();
  if (!prompt) { $("#compare-status").textContent = "Enter a user prompt in section 1 first."; return; }
  compareButton.disabled = true;
  $("#compare-status").textContent = "Running both prompt versions...";
  try {
    const data = await postJson("/api/compare", {
      system_prompt: $("#system").value,
      user_prompt: prompt,
      alternative_system_prompt: $("#alternative-system").value,
      ...commonSettings()
    });
    $("#answer-a").textContent = data.first.answer;
    $("#answer-b").textContent = data.second.answer;
    showUsage("#usage-a", data.first);
    showUsage("#usage-b", data.second);
    $("#compare-status").textContent = "Comparison completed using " + data.model + ".";
  } catch (error) { $("#compare-status").textContent = error.message; }
  finally { compareButton.disabled = false; }
});

evaluateButton.addEventListener("click", async () => {
  evaluateButton.disabled = true;
  $("#evaluation-status").textContent = "Running the evaluation questions...";
  $("#evaluation-results").replaceChildren();
  const cases = [
    { question: "What is evaporation?", expected_keywords: ["water", "vapor"] },
    { question: "What force pulls objects toward Earth?", expected_keywords: ["gravity", "Earth"] },
    { question: "What do plants need for photosynthesis?", expected_keywords: ["sunlight", "water"] }
  ];
  try {
    const data = await postJson("/api/evaluate", {
      system_prompt: $("#evaluation-system").value,
      temperature: 0.2,
      max_tokens: 300,
      cases
    });
    const summary = document.createElement("p");
    summary.className = "score";
    summary.textContent = "Average keyword coverage: " + Math.round(data.average_score * 100) + "%";
    $("#evaluation-results").append(summary);
    data.results.forEach((item, index) => {
      const card = document.createElement("article");
      card.className = "evaluation-card";
      const heading = document.createElement("h3");
      heading.textContent = (index + 1) + ". " + item.question;
      const answer = document.createElement("p");
      answer.textContent = item.answer;
      const score = document.createElement("p");
      score.className = "muted";
      score.textContent = "Keyword coverage: " + Math.round(item.score * 100) +
        "% · Matched: " + (item.matched_keywords.join(", ") || "none") +
        " · Missing: " + (item.missing_keywords.join(", ") || "none");
      card.append(heading, answer, score);
      $("#evaluation-results").append(card);
    });
    $("#evaluation-status").textContent = "Evaluation completed. Review answers manually too.";
  } catch (error) { $("#evaluation-status").textContent = error.message; }
  finally { evaluateButton.disabled = false; }
});
