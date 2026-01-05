async function compare() {
    const prompt = document.getElementById("prompt").value;

    if (!prompt) {
        alert("Enter a prompt first!");
        return;
    }

    try {
        const response = await fetch("/compare", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ prompt })
        });

        const data = await response.json();

        document.getElementById("openai").innerText = data.OpenAI;
        document.getElementById("claude").innerText = data.claude;
        document.getElementById("gemini").innerText = data.Gemini;

    } catch (err) {
        console.error(err);
        alert("Backend error. Check console.");
    }
}
