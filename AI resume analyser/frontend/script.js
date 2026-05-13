async function analyzeResume() {

    const fileInput = document.getElementById("resume");
    const result = document.getElementById("result");

    // Check if file selected
    if (fileInput.files.length === 0) {
        result.textContent = "Please select a resume file.";
        return;
    }

    const formData = new FormData();
    formData.append("resume", fileInput.files[0]);

    result.textContent = "Analyzing resume...";

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/analyze",
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        if (data.analysis) {
            result.textContent = data.analysis;
        }
        else {
            result.textContent = data.error;
        }

    } catch(error) {

        result.textContent =
            "Error connecting to backend";
    }
}