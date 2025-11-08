// When the button is clicked, show an alert
function showAlert() {
    alert("Hello from Django + JavaScript!");
}

// // Simple fade-in animation for greeting text
// document.addEventListener("DOMContentLoaded", () => {
//     const greeting = document.querySelector(".greeting");
//     if (greeting) {
//         greeting.style.opacity = 0;
//         setTimeout(() => {
//             greeting.style.transition = "opacity 2s";
//             greeting.style.opacity = 1;
//         }, 300);
//     }
// });
// Handle AJAX form submission
document.addEventListener("DOMContentLoaded", () => {
    const form = document.querySelector("#ajax-form");
    if (!form) return;

    form.addEventListener("submit", function (e) {
        e.preventDefault();  // Stop normal form submission

        const formData = new FormData(form);
        const csrfToken = document.querySelector("[name=csrfmiddlewaretoken]").value;

        fetch("/ajax-greet/", {
            method: "POST",
            headers: {
                "X-CSRFToken": csrfToken
            },
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            const messageBox = document.querySelector("#response-message");
            if (data.message) {
                messageBox.textContent = data.message;
                messageBox.style.color = "green";
            } else {
                messageBox.textContent = data.error || "Something went wrong.";
                messageBox.style.color = "red";
            }
        })
        .catch(error => console.error("Error:", error));
    });
});
