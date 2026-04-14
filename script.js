let chart;

async function analyze() {

    const url = document.getElementById("url").value;
    const loading = document.getElementById("loading");

    loading.classList.remove("hidden");

    const form = new FormData();
    form.append("input_url", url);

    const res = await fetch("http://127.0.0.1:8000/analyze", {
        method: "POST",
        body: form
    });

    const data = await res.json();

    loading.classList.add("hidden");

    const r = data.final_results;

    document.getElementById("results").innerHTML = `
        <div class="card">
            <h3>😊 Sentiment</h3>
            <p>${r.sentiment?.positive_percent.toFixed(2)}% Positive</p>
        </div>

        <div class="card">
            <h3>⚠️ Toxicity</h3>
            <p>${r.toxicity?.toxicity_score.toFixed(2)}</p>
        </div>

        <div class="card">
            <h3>📌 Topics</h3>
            <p>${(r.topics?.topics || []).join(", ")}</p>
        </div>

        <div class="card">
            <h3>🚫 Spam</h3>
            <p>${r.spam?.spam_ratio.toFixed(2)}</p>
        </div>

        <div class="card">
            <h3>🔥 Engagement</h3>
            <p>${r.engagement?.engagement_level}</p>
        </div>

        <div class="card">
            <h3>🧠 Summary</h3>
            <p>${r.summary || "Analysis complete."}</p>
        </div>
    `;

    // Chart
    const sentiment = r.sentiment;

    const ctx = document.getElementById("sentimentChart").getContext("2d");

    if (chart) chart.destroy();

    chart = new Chart(ctx, {
        type: "pie",
        data: {
            labels: ["Positive", "Negative"],
            datasets: [{
                data: [
                    sentiment.positive_percent,
                    sentiment.negative_percent
                ]
            }]
        }
    });

    localStorage.setItem("agent_logs", JSON.stringify(data.agent_workings));
}