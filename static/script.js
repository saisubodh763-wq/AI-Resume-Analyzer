
document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("analyzerForm");
    const resumeFile = document.getElementById("resumeFile");
    const jobDescription = document.getElementById("jobDescription");
    const fileName = document.getElementById("fileName");
    const charCount = document.getElementById("charCount");
    const statusMessage = document.getElementById("statusMessage");

    // Disable browser's default validation
    form.noValidate = true;

    // Show selected file name
    resumeFile.addEventListener("change", function () {
        fileName.textContent = resumeFile.files.length
            ? resumeFile.files[0].name
            : "No file selected";
    });

    // Character counter
    jobDescription.addEventListener("input", function () {
        charCount.textContent = jobDescription.value.length;
    });

    // Form validation
    form.addEventListener("submit", function (event) {

        event.preventDefault();

        statusMessage.style.display = "block";
        statusMessage.style.color = "#dc2626";
        statusMessage.textContent = "";

        if (!resumeFile.files.length) {
            statusMessage.textContent = "Please upload a resume.";
            return;
        }

        if (!resumeFile.files[0].name.toLowerCase().endsWith(".pdf")) {
            statusMessage.textContent = "Please select a PDF file.";
            return;
        }

        if (!jobDescription.value.trim()) {
            statusMessage.textContent = "Please enter a job description.";
            return;
        }

        if (jobDescription.value.trim().length < 30) {
            statusMessage.textContent =
                "Job description must contain at least 30 characters.";
            return;
        }

        statusMessage.style.color = "#16a34a";
        statusMessage.textContent = "Analyzing your resume...";

        HTMLFormElement.prototype.submit.call(form);
    });

});
