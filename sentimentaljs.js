async function getSentiment() {
  const score = document.getElementById('score').value;
  try {
    const response = await fetch('http://127.0.0.1:5000/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ score: score })
    });

    const data = await response.json();
    console.log("✅ Response:", data); // ← Check console
    document.getElementById('result').innerText =
      `Sentiment: ${data.sentiment}\nComment: "${data.comment}"`;
  } catch (error) {
    console.error("❌ Fetch error:", error);
    document.getElementById('result').innerText = "Something went wrong.";
  }
}