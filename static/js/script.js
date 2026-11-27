function validateLogin() {

    const email =
        document.getElementById("email").value.trim();

    const password =
        document.getElementById("password").value.trim();

    const emailError =
        document.getElementById("emailError");

    const passwordError =
        document.getElementById("passwordError");


    emailError.textContent = "";
    passwordError.textContent = "";


    let valid = true;


    if (email === "") {

        emailError.textContent =
            "Please enter your email address.";

        valid = false;
    }


    if (password === "") {

        passwordError.textContent =
            "Please enter your password.";

        valid = false;
    }


    if (!valid) {
        return false;
    }


    
    return true;
}