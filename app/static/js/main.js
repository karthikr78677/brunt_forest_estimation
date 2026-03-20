document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");
    const processButton = document.querySelector("button[type='submit']");

    if (form) {
        form.addEventListener("submit", function () {

            // Disable button to prevent double submission
            processButton.disabled = true;
            processButton.innerText = "Processing... Please wait";

            // Optional: Add loading spinner
            const loader = document.createElement("div");
            loader.innerHTML = `
                <div style="margin-top:20px;">
                    <p>Processing satellite data... This may take a few seconds.</p>
                </div>
            `;
            form.appendChild(loader);
        });
    }

});