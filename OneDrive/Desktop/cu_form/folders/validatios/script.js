const form = document.getElementById("form");
const username = document.getElementById("fname");
const fname_error = document.getElementById("error");

form.addEventListener('submit', function(event) {
    event.preventDefault();

    const username1 = username.value.trim();
    fname_error.textContent = ""; // Clear previous error message
    if (username1 === "") {
        fname_error.textContent = "Please enter your first name";
        return;
    } else if(username1.length < 5) {
        fname_error.textContent = "First name must be at least 5 characters long";
        return;
    } else {
        fname_error.textContent = ""; // Clear error message if validation passes
    }
});