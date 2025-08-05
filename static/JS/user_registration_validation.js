document.addEventListener("DOMContentLoaded", function () {
    const form = document.getElementById("registration-form");
    const emailInput = document.getElementById("email");
    const emailError = document.getElementById("emailError");
    const passwordInput = document.getElementById("password");
    const passwordError = document.getElementById("passwordError");
    const confirmPasswordInput = document.getElementById("confirmPassword");
    const confirmPasswordError = document.getElementById("confirmPasswordError");

    form.addEventListener("submit", function (event) {
        if (!validate()) {
            event.preventDefault();
        }
    });

    emailInput.addEventListener("blur", () => validateEmail(emailInput, emailError));
    passwordInput.addEventListener("blur", () => validatePassword(passwordInput, passwordError));
    confirmPasswordInput.addEventListener("blur", () => validateConfirmation(confirmPasswordInput, confirmPasswordError));
});

function validate() {
    let invalid = false;

    const emailInput = document.getElementById("email");
    const emailError = document.getElementById("emailError");
    validateEmail(emailInput, emailError);
    if (emailError.textContent.trim() !== "") invalid = true;

    const passwordInput = document.getElementById("password");
    const passwordError = document.getElementById("passwordError");
    validatePassword(passwordInput, passwordError);
    if (passwordError.textContent.trim() !== "") invalid = true;

    const confirmPasswordInput = document.getElementById("confirmPassword");
    const confirmPasswordError = document.getElementById("confirmPasswordError");
    validateConfirmation(confirmPasswordInput, confirmPasswordError);
    if (confirmPasswordError.textContent.trim() !== "") invalid = true;

    return !invalid;
}

function validateEmail(inputElement, errorElement) {
    const email = inputElement.value.trim();
    const regex = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/; //regEx from https://www.regular-expressions.info/email.html

    if (email && !regex.test(email)) {
        errorElement.textContent = "Invalid email address.";
    } else if (!email) {
        errorElement.textContent = "Please enter email."
    } else {
        errorElement.textContent = "";
    }
}

function validatePassword(inputElement, errorElement) {
    const password = inputElement.value.trim();
    const regex = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^()\-\]])[\S]{10,}$/;

    if (password && !regex.test(password) || !password) {
        errorElement.textContent = "Password must be at least 10 characters long, with no spaces and include at least one uppercase letter, one lowercase letter, one number and one special character.";
    } else {
        errorElement.textContent = "";
    }
}

function validateConfirmation(inputElement, errorElement) {
    const confirmPassword = inputElement.value.trim();
    const password = document.getElementById("password").value.trim();

    if (confirmPassword && confirmPassword !== password || !confirmPassword) {
        errorElement.textContent = "Passwords do not match.";
    } else {
        errorElement.textContent = "";
    }
}

