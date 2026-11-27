
// =====================================================
// INSURECONNECT — LOGIN JAVASCRIPT
// =====================================================

document.addEventListener("DOMContentLoaded", () => {
    const loginForm = document.getElementById("loginForm");
    const emailInput = document.getElementById("email");
    const passwordInput = document.getElementById("password");
    const toggleButton = document.getElementById("togglePassword");

    // Password visibility
    if (toggleButton && passwordInput) {
        toggleButton.addEventListener("click", () => {
            const showPassword = passwordInput.type === "password";

            passwordInput.type = showPassword ? "text" : "password";
            toggleButton.setAttribute(
                "aria-label",
                showPassword ? "Hide password" : "Show password"
            );
            toggleButton.setAttribute("aria-pressed", String(showPassword));
        });
    }

    // Login form validation
    if (loginForm) {
        loginForm.addEventListener("submit", (event) => {
            if (!validateLogin()) {
                event.preventDefault();
            }
        });
    }

    // Forgot password
    const forgotLink = document.querySelector(".forgot-link");

    if (forgotLink) {
        forgotLink.addEventListener("click", (event) => {
            event.preventDefault();
            forgotPassword();
        });
    }

    // Clear validation message while typing
    [emailInput, passwordInput].forEach((input) => {
        if (input) {
            input.addEventListener("input", () => {
                input.setCustomValidity("");
            });
        }
    });
});


// =====================================================
// LOGIN VALIDATION
// =====================================================

function validateLogin() {
    const emailInput = document.getElementById("email");
    const passwordInput = document.getElementById("password");

    if (!emailInput || !passwordInput) {
        return true;
    }

    const email = emailInput.value.trim();
    const password = passwordInput.value;

    const emailPattern = /^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$/;

    if (!email) {
        alert("Please enter your email address.");
        emailInput.focus();
        return false;
    }

    if (!emailPattern.test(email)) {
        alert("Please enter a valid email address.");
        emailInput.focus();
        return false;
    }

    if (!password.trim()) {
        alert("Please enter your password.");
        passwordInput.focus();
        return false;
    }

    return true;
}


// =====================================================
// FORGOT PASSWORD
// =====================================================

function forgotPassword() {
    const emailInput = document.getElementById("email");

    if (!emailInput) {
        return;
    }

    const email = emailInput.value.trim();
    const emailPattern = /^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$/;

    if (!email) {
        alert("Please enter your registered email address first.");
        emailInput.focus();
        return;
    }

    if (!emailPattern.test(email)) {
        alert("Please enter a valid email address.");
        emailInput.focus();
        return;
    }

    alert(
        "Password recovery is not connected yet.\n\n" +
        "Registered email: " + email
    );
}
