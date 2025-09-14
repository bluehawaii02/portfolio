// Handle login form submission
document.getElementById('loginForm').addEventListener('submit', function(event) {
    event.preventDefault();
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    // Retrieve stored credentials
    const storedUsername = localStorage.getItem('username');
    const storedPassword = localStorage.getItem('password');

    // Validate credentials
    if (username === storedUsername && password === storedPassword) {
        window.location.href = 'home.html'; // Redirect to welcome page
    } else {
        document.getElementById('error-message').textContent = 'Invalid username or password';
    }
});

// Handle show password checkbox
document.getElementById('showPassword').addEventListener('change', function() {
    const passwordField = document.getElementById('password');
    if (this.checked) {
        passwordField.type = 'text';
    } else {
        passwordField.type = 'password';
    }
});

// Handle sign-up button click
document.getElementById('signupbutton').addEventListener('click', function() {
    window.location.href = 'signup.html';
});

// Handle sign-up form submission
document.getElementById('signupForm').addEventListener('submit', function(event) {
    event.preventDefault();
    const newUsername = document.getElementById('newUsername').value;
    const newPassword = document.getElementById('newPassword').value;

    console.log('sign-up form submitted');
    console.log('newUsername:', newUsername);
    console.log('newPassword:', newPassword

    // Save credentials to local storage
    localStorage.setItem('username', newUsername);
    localStorage.setItem('password', newPassword);

    // Display success message
    document.getElementById('signup-success-message').textContent = 'Account createed successfully! Redurecting to home page...';

    // Redirect to home page after a short delay
    setTimeout(function() {
        window.location.href = 'home.html';
    }, 2000); // 2-second delay
});