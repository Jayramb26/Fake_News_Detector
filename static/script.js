console.log("✅ script.js loaded");

document.getElementById("analyzeBtn").addEventListener("click", async () => {
    const text = document.getElementById("newsText").value.trim();
    const resultDiv = document.getElementById("result");

    if (!text) {
        resultDiv.innerHTML = "<p style='color:red'>⚠️ Please enter some text.</p>";
        return;
    }

    try {
        const res = await fetch("/api/analyze_text", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ text })
        });

        const data = await res.json();

        if (data.error) {
            resultDiv.innerHTML = `<p style='color:red'>${data.error}</p>`;
        } else {
            const [v, e] = data.result.split("EXPLANATION:");

const verdict = v.replace("VERDICT:", "").trim();
const explanation = e.trim();

resultDiv.innerHTML = `
    <h2 style="color:${verdict === "Correct" ? "green" : "red"};">
        ${verdict}
    </h2>
    <p>${explanation}</p>
`;

        }
    } catch (err) {
        console.error("❌ Error:", err);
        resultDiv.innerHTML = "<p style='color:red'>Server error — check console.</p>";
    }
});
