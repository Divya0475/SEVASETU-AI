/* ==========================================================
   SevaSetu AI Registration
========================================================== */

const API_URL = "http://127.0.0.1:8000";

const registerForm = document.getElementById("registerForm");

const fullNameInput = document.getElementById("fullname");

const emailInput = document.getElementById("email");

const passwordInput = document.getElementById("password");

const confirmPasswordInput = document.getElementById("confirmPassword");

const registerButton = document.querySelector(".register-btn");


/* ==========================================================
   REDIRECT IF ALREADY LOGGED IN
========================================================== */

window.addEventListener("DOMContentLoaded", () => {

    const token = localStorage.getItem("access_token");

    if (token) {

        window.location.href = "/dashboard.html";

    }

});


/* ==========================================================
   TOAST MESSAGE
========================================================== */

function showToast(message, type = "success") {

    let toast = document.querySelector(".toast");

    if (!toast) {

        toast = document.createElement("div");

        toast.className = "toast";

        document.body.appendChild(toast);

    }

    toast.className = `toast ${type} show`;

    toast.textContent = message;

    setTimeout(() => {

        toast.classList.remove("show");

    }, 3000);

}


/* ==========================================================
   BUTTON LOADING
========================================================== */

function setLoading(isLoading) {

    if (isLoading) {

        registerButton.classList.add("loading");

        registerButton.disabled = true;

    }

    else {

        registerButton.classList.remove("loading");

        registerButton.disabled = false;

    }

}

/* ==========================================================
   EMAIL VALIDATION
========================================================== */

function isValidEmail(email) {

    const pattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    return pattern.test(email);

}


/* ==========================================================
   SHOW INPUT ERROR
========================================================== */

function showInputError(input, message) {

    const inputBox = input.closest(".input-box");

    inputBox.classList.remove("success");

    inputBox.classList.add("error");

    showToast(message, "error");

}


/* ==========================================================
   SHOW INPUT SUCCESS
========================================================== */

function showInputSuccess(input) {

    const inputBox = input.closest(".input-box");

    inputBox.classList.remove("error");

    inputBox.classList.add("success");

}


/* ==========================================================
   CLEAR INPUT STATE
========================================================== */

function clearInputState(input) {

    const inputBox = input.closest(".input-box");

    inputBox.classList.remove("error");

    inputBox.classList.remove("success");

}


/* ==========================================================
   FORM VALIDATION
========================================================== */

function validateForm() {

    let valid = true;

    const fullName = fullNameInput.value.trim();

    const email = emailInput.value.trim();

    const password = passwordInput.value.trim();

    const confirmPassword = confirmPasswordInput.value.trim();


    clearInputState(fullNameInput);

    clearInputState(emailInput);

    clearInputState(passwordInput);

    clearInputState(confirmPasswordInput);


    /* ---------------- Full Name ---------------- */

    if (fullName === "") {

        showInputError(

            fullNameInput,

            "Full name is required."

        );

        valid = false;

    }

    else if (fullName.length < 3) {

        showInputError(

            fullNameInput,

            "Full name must contain at least 3 characters."

        );

        valid = false;

    }

    else {

        showInputSuccess(fullNameInput);

    }


    /* ---------------- Email ---------------- */

    if (email === "") {

        showInputError(

            emailInput,

            "Email is required."

        );

        valid = false;

    }

    else if (!isValidEmail(email)) {

        showInputError(

            emailInput,

            "Please enter a valid email."

        );

        valid = false;

    }

    else {

        showInputSuccess(emailInput);

    }


    /* ---------------- Password ---------------- */

    if (password === "") {

        showInputError(

            passwordInput,

            "Password is required."

        );

        valid = false;

    }

    else if (password.length < 6) {

        showInputError(

            passwordInput,

            "Password must contain at least 6 characters."

        );

        valid = false;

    }

    else {

        showInputSuccess(passwordInput);

    }


    /* ---------------- Confirm Password ---------------- */

    if (confirmPassword === "") {

        showInputError(

            confirmPasswordInput,

            "Please confirm your password."

        );

        valid = false;

    }

    else if (password !== confirmPassword) {

        showInputError(

            confirmPasswordInput,

            "Passwords do not match."

        );

        valid = false;

    }

    else {

        showInputSuccess(confirmPasswordInput);

    }

    return valid;

}


/* ==========================================================
   REMOVE ERRORS WHILE TYPING
========================================================== */

[
    fullNameInput,
    emailInput,
    passwordInput,
    confirmPasswordInput

].forEach(input => {

    input.addEventListener("input", () => {

        clearInputState(input);

    });

});

/* ==========================================================
   REGISTER USER
========================================================== */

async function registerUser(name, email, password) {

    setLoading(true);

    try {

        const response = await fetch(

            `${API_URL}/register`,

            {

                method: "POST",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify({

                    name: name,

                    email: email,

                    password: password

                })

            }

        );

        const data = await response.json();

        if (!response.ok) {

            throw new Error(

                data.detail ||

                "Registration failed."

            );

        }

        showToast(

            "Registration successful! Redirecting to login...",

            "success"

        );

        setTimeout(() => {

            window.location.href = "/login.html";

        }, 1800);

    }

    catch (error) {

        console.error(error);

        showToast(

            error.message,

            "error"

        );

    }

    finally {

        setLoading(false);

    }

}

/* ==========================================================
   REGISTER FORM SUBMIT
========================================================== */

registerForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    if (!validateForm()) {

        return;

    }

    const name = fullNameInput.value.trim();

    const email = emailInput.value.trim();

    const password = passwordInput.value.trim();

    await registerUser(

        name,

        email,

        password

    );

});


/* ==========================================================
   AUTO FOCUS
========================================================== */

window.addEventListener("load", () => {

    fullNameInput.focus();

});


/* ==========================================================
   ENTER KEY SUPPORT
========================================================== */

confirmPasswordInput.addEventListener("keypress", function (event) {

    if (event.key === "Enter") {

        event.preventDefault();

        registerForm.requestSubmit();

    }

});


/* ==========================================================
   PASSWORD VISIBILITY TOGGLE
========================================================== */

function createPasswordToggle(inputElement) {

    const inputBox = inputElement.parentElement;

    const toggleIcon = document.createElement("i");

    toggleIcon.className = "ri-eye-line password-toggle";

    inputBox.appendChild(toggleIcon);

    toggleIcon.addEventListener("click", () => {

        if (inputElement.type === "password") {

            inputElement.type = "text";

            toggleIcon.classList.remove("ri-eye-line");

            toggleIcon.classList.add("ri-eye-off-line");

        }

        else {

            inputElement.type = "password";

            toggleIcon.classList.remove("ri-eye-off-line");

            toggleIcon.classList.add("ri-eye-line");

        }

    });

}


createPasswordToggle(passwordInput);

createPasswordToggle(confirmPasswordInput);


/* ==========================================================
   CLEAR VALIDATION WHILE TYPING
========================================================== */

[
    fullNameInput,
    emailInput,
    passwordInput,
    confirmPasswordInput

].forEach(input => {

    input.addEventListener("input", () => {

        clearInputState(input);

    });

});

/* ==========================================================
   AUTHENTICATION HELPERS
========================================================== */

/**
 * Returns JWT token if available.
 */
function getToken() {

    return localStorage.getItem("access_token");

}


/**
 * Returns true if the user is already logged in.
 */
function isAuthenticated() {

    return !!getToken();

}


/* ==========================================================
   NETWORK STATUS
========================================================== */

window.addEventListener("offline", () => {

    showToast(

        "No internet connection.",

        "error"

    );

});


window.addEventListener("online", () => {

    showToast(

        "Internet connection restored.",

        "success"

    );

});


/* ==========================================================
   GENERIC API REQUEST
========================================================== */

async function apiRequest(url, options = {}) {

    try {

        const response = await fetch(

            url,

            options

        );

        const data = await response.json();

        if (!response.ok) {

            throw new Error(

                data.detail ||

                "Something went wrong."

            );

        }

        return data;

    }

    catch (error) {

        console.error(

            "API Error:",

            error

        );

        throw error;

    }

}


/* ==========================================================
   PASSWORD STRENGTH INDICATOR
========================================================== */

passwordInput.addEventListener("input", () => {

    const password = passwordInput.value.trim();

    const inputBox = passwordInput.closest(".input-box");

    inputBox.classList.remove("error");

    inputBox.classList.remove("success");

    if (password.length >= 8) {

        inputBox.classList.add("success");

    }

});


/* ==========================================================
   CONFIRM PASSWORD MATCH
========================================================== */

confirmPasswordInput.addEventListener("input", () => {

    const password = passwordInput.value;

    const confirm = confirmPasswordInput.value;

    const inputBox = confirmPasswordInput.closest(".input-box");

    inputBox.classList.remove("error");

    inputBox.classList.remove("success");

    if (confirm.length === 0) {

        return;

    }

    if (password === confirm) {

        inputBox.classList.add("success");

    }

    else {

        inputBox.classList.add("error");

    }

});

/* ==========================================================
   RESET FORM
========================================================== */

function resetForm() {

    registerForm.reset();

    [

        fullNameInput,

        emailInput,

        passwordInput,

        confirmPasswordInput

    ].forEach(input => {

        clearInputState(input);

    });

}


/* ==========================================================
   PAGE INITIALIZATION
========================================================== */

window.addEventListener("load", () => {

    console.log(

        "SevaSetu AI Registration Initialized"

    );

});


/* ==========================================================
   CHECK AUTHENTICATION
========================================================== */

if (isAuthenticated()) {

    console.log(

        "User already authenticated."

    );

}


/* ==========================================================
   GLOBAL ERROR HANDLER
========================================================== */

window.addEventListener("error", (event) => {

    console.error(

        "Unexpected Error:",

        event.error

    );

});


/* ==========================================================
   UNHANDLED PROMISE REJECTIONS
========================================================== */

window.addEventListener(

    "unhandledrejection",

    (event) => {

        console.error(

            "Unhandled Promise:",

            event.reason

        );

    }

);


/* ==========================================================
   RESET FORM AFTER SUCCESSFUL REGISTRATION
========================================================== */

/*
Replace this section inside registerUser()

-------------------------------------------------

showToast(
    "Registration successful! Redirecting to login...",
    "success"
);

-------------------------------------------------

with

-------------------------------------------------

resetForm();

showToast(
    "Registration successful! Redirecting to login...",
    "success"
);

-------------------------------------------------

This clears the form before redirecting.
*/


/* ==========================================================
   END
========================================================== */

console.log(

    "SevaSetu AI Register.js Loaded Successfully"

);