function RunSentimentAnalysis() {
    const textToAnalyze = document.getElementById("textToAnalyze").value.trim();
    const output = document.getElementById("system_response");

    if (!textToAnalyze) {
        output.textContent = "Invalid text! Please try again!";
        return;
    }

    const xhttp = new XMLHttpRequest();
    xhttp.onreadystatechange = function () {
        if (this.readyState === 4) {
            if (this.status === 200) {
                output.textContent = this.responseText;
            } else if (this.status === 400) {
                output.textContent = "Invalid text! Please try again!";
            } else {
                output.textContent = "Unable to analyze text. Please try again.";
            }
        }
    };

    xhttp.open(
        "GET",
        "/emotionDetector?textToAnalyze=" + encodeURIComponent(textToAnalyze),
        true
    );
    xhttp.send();
}
