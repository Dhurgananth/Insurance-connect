
// =====================================================
// INSURECONNECT — REGISTRATION JAVASCRIPT
// =====================================================

document.addEventListener("DOMContentLoaded", () => {
    const registerForm = document.getElementById("registerForm");

    // Password visibility buttons
    setupRegisterPasswordToggle("password", "passwordButton");
    setupRegisterPasswordToggle("confirmPassword", "confirmButton");

    // Form submission
    if (registerForm) {
        registerForm.addEventListener("submit", (event) => {
            if (!validateRegistration()) {
                event.preventDefault();
                return;
            }

            // Show loading state while the form is submitted
            const button = document.getElementById("registerButton");
            const buttonText = document.getElementById("buttonText");
            const spinner = document.getElementById("loadingSpinner");

            if (button) {
                button.disabled = true;
            }

            if (buttonText) {
                buttonText.textContent = "Creating Account...";
            }

            if (spinner) {
                spinner.classList.add("active");
            }
        });
    }

    // Remove individual error messages while typing
    const fields = [
        ["fullname", "nameError"],
        ["email", "emailError"],
        ["password", "passwordError"],
        ["confirmPassword", "confirmError"]
    ];

    fields.forEach(([fieldId, errorId]) => {
        const field = document.getElementById(fieldId);

        if (field) {
            field.addEventListener("input", () => {
                clearRegisterError(errorId);
            });
        }
    });
});


// =====================================================
// REGISTRATION VALIDATION
// =====================================================

function validateRegistration() {
    let isValid = true;

    const name = document.getElementById("fullname");
    const email = document.getElementById("email");
    const password = document.getElementById("password");
    const confirmPassword = document.getElementById("confirmPassword");
    const terms = document.getElementById("terms");

    // Clear old errors
    [
        "nameError",
        "emailError",
        "passwordError",
        "confirmError",
        "termsError"
    ].forEach(clearRegisterError);

    if (!name || !email || !password || !confirmPassword || !terms) {
        return true;
    }

    // Full name
    const nameValue = name.value.trim();

    if (!nameValue) {
        showRegisterError("nameError", "Please enter your full name.");
        isValid = false;
    } else if (nameValue.length < 3) {
        showRegisterError("nameError", "Name must contain at least 3 characters.");
        isValid = false;
    }

    // Email
    const emailValue = email.value.trim();
    const emailPattern = /^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$/;

    if (!emailValue) {
        showRegisterError("emailError", "Please enter your email address.");
        isValid = false;
    } else if (!emailPattern.test(emailValue)) {
        showRegisterError("emailError", "Please enter a valid email address.");
        isValid = false;
    }

    // Password
    const passwordValue = password.value;

    if (!passwordValue) {
        showRegisterError("passwordError", "Please create a password.");
        isValid = false;
    } else if (passwordValue.length < 8) {
        showRegisterError("passwordError", "Password must contain at least 8 characters.");
        isValid = false;
    } else if (!/[A-Z]/.test(passwordValue)) {
        showRegisterError("passwordError", "Include at least one uppercase letter.");
        isValid = false;
    } else if (!/[0-9]/.test(passwordValue)) {
        showRegisterError("passwordError", "Include at least one number.");
        isValid = false;
    }

    // Confirm password
    if (!confirmPassword.value) {
        showRegisterError("confirmError", "Please confirm your password.");
        isValid = false;
    } else if (passwordValue !== confirmPassword.value) {
        showRegisterError("confirmError", "Passwords do not match.");
        isValid = false;
    }

    // Terms and conditions
    if (!terms.checked) {
        showRegisterError("termsError", "Please accept the Terms of Use and Privacy Policy.");
        isValid = false;
    }

    // Focus first invalid field
    if (!isValid) {
        const firstInvalid = document.querySelector(
            ".error-message:not(:empty)"
        );

        if (firstInvalid) {
            const parent = firstInvalid.closest(".form-group");
            const field = parent ? parent.querySelector("input") : null;

            if (field) {
                field.focus();
            }
        }
    }

    return isValid;
}


// =====================================================
// SHOW VALIDATION ERRORS
// =====================================================

function showRegisterError(elementId, message) {
    const element = document.getElementById(elementId);

    if (element) {
        element.textContent = message;
    }
}

function clearRegisterError(elementId) {
    const element = document.getElementById(elementId);

    if (element) {
        element.textContent = "";
    }
}


// =====================================================
// PASSWORD VISIBILITY
// =====================================================

function setupRegisterPasswordToggle(inputId, buttonId) {
    const input = document.getElementById(inputId);
    const button = document.getElementById(buttonId);

    if (!input || !button) {
        return;
    }

    button.addEventListener("click", () => {
        const showPassword = input.type === "password";

        input.type = showPassword ? "text" : "password";
        button.textContent = showPassword ? "Hide" : "Show";
        button.setAttribute(
            "aria-label",
            showPassword ? "Hide password" : "Show password"
        );
        button.setAttribute("aria-pressed", String(showPassword));
    });
}
