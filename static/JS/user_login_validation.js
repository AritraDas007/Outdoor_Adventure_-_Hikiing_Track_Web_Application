document.addEventListener("DOMContentLoaded", function () {
    const form = document.getElementById("login-form");
    const emailInput = document.getElementById("username");
    const emailError = document.getElementById("usernameError");
    const passwordInput = document.getElementById("password");
    const passwordError = document.getElementById("passwordError");
    const loginButton = document.getElementById("logIn");

    form.addEventListener("submit", function (event) {
        if (!validate()) {
            event.preventDefault();
        }
    });

    emailInput.addEventListener("blur", () => validateEmail(emailInput, emailError));
    passwordInput.addEventListener("blur", () => validatePassword(passwordInput, passwordError));
});

function validate() {
    let invalid = false;

    const emailInput = document.getElementById("username");
    const emailError = document.getElementById("usernameError");
    validateEmail(emailInput, emailError);
    if (emailError.textContent.trim() !== "") invalid = true;

    const passwordInput = document.getElementById("password");
    const passwordError = document.getElementById("passwordError");
    validatePassword(passwordInput, passwordError);
    if (passwordError.textContent.trim() !== "") invalid = true;

    return !invalid;
}

function validateEmail(inputElement, errorElement) {
    const email = inputElement.value.trim();
    const regex = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/; //regEx from https://www.regular-expressions.info/email.html

    if (email && !regex.test(email) || !email) {
        errorElement.textContent = "Invalid email address.";
    } else {
        errorElement.textContent = "";
    }
}

function validatePassword(inputElement, errorElement) {
    const password = inputElement.value.trim();
    if (!password) {
        errorElement.textContent = "Please enter password.";
    } else {
        errorElement.textContent = "";
    }
}
