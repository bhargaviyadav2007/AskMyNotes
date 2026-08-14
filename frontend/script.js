const API_URL = "http://127.0.0.1:8000";


// Upload PDF or TXT file
async function uploadFile() {

    const fileInput = document.getElementById("fileInput");
    const fileStatus = document.getElementById("fileStatus");

    if (fileInput.files.length === 0) {
        fileStatus.textContent = "Please choose a file first.";
        return;
    }

    const file = fileInput.files[0];

    const formData = new FormData();

    formData.append("file", file);

    fileStatus.textContent = "Uploading...";

    try {

        const response = await fetch(
            `${API_URL}/upload`,
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        fileStatus.textContent =
            data.message + ": " + data.filename;

    } catch (error) {

        console.error(error);

        fileStatus.textContent =
            "Could not connect to the backend.";
    }
}


// Ask a question
async function askQuestion() {

    const questionInput =
        document.getElementById("question");

    const answer =
        document.getElementById("answer");

    const question =
        questionInput.value.trim();

    if (question === "") {

        answer.textContent =
            "Please enter a question.";

        return;
    }

    answer.textContent = "Thinking...";

    try {

        const response = await fetch(
            `${API_URL}/ask`,
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    question: question
                })
            }
        );

        const data = await response.json();

        answer.textContent = data.answer;

    } catch (error) {

        console.error(error);

        answer.textContent =
            "Could not connect to the backend.";
    }
}