function toggleSource() {
    const youtubeSelected = document.querySelector(
        'input[value="youtube"]'
    ).checked;

    const youtubeBox = document.getElementById("youtube-box");
    const localBox = document.getElementById("local-box");

    const youtubeInput = document.getElementById("youtube_url");
    const localInput = document.getElementById("video_file");

    if (youtubeSelected) {
        youtubeBox.classList.remove("hidden");
        localBox.classList.add("hidden");

        youtubeInput.required = true;
        localInput.required = false;
    } else {
        youtubeBox.classList.add("hidden");
        localBox.classList.remove("hidden");

        youtubeInput.required = false;
        localInput.required = true;
    }
}

document.addEventListener("DOMContentLoaded", function () {
    const form = document.getElementById("reel-form");
    const loadingScreen = document.getElementById("loading-screen");
    const generateBtn = document.getElementById("generate-btn");
    const uploadBox = document.querySelector(".upload-box");
    const fileInput = document.getElementById("video_file");

    if (form) {
        form.addEventListener("submit", function () {
            loadingScreen.classList.remove("hidden");

            generateBtn.disabled = true;
            generateBtn.textContent = "Generating...";
        });
    }

    if (uploadBox && fileInput) {
        uploadBox.addEventListener("dragover", function (e) {
            e.preventDefault();
            uploadBox.style.transform = "scale(1.02)";
        });

        uploadBox.addEventListener("dragleave", function () {
            uploadBox.style.transform = "scale(1)";
        });

        uploadBox.addEventListener("drop", function (e) {
            e.preventDefault();

            uploadBox.style.transform = "scale(1)";

            if (e.dataTransfer.files.length > 0) {
                fileInput.files = e.dataTransfer.files;
            }
        });
    }
});