/* ==========================================================
   SevaSetu AI Login
========================================================== */

const API_URL = "http://127.0.0.1:8000";

const loginForm = document.getElementById("loginForm");

const emailInput = document.getElementById("email");

const passwordInput = document.getElementById("password");

const loginButton = document.querySelector(".login-btn");


/* ==========================================================
   CHECK IF USER ALREADY LOGGED IN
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

    toast.innerHTML = message;

    setTimeout(() => {

        toast.classList.remove("show");

    }, 3000);

}


/* ==========================================================
   BUTTON LOADING
========================================================== */

function setLoading(isLoading) {

    if (isLoading) {

        loginButton.classList.add("loading");

        loginButton.disabled = true;

    }

    else {

        loginButton.classList.remove("loading");

        loginButton.disabled = false;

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
   VALIDATE FORM
========================================================== */

function validateForm() {

    let valid = true;

    const email = emailInput.value.trim();

    const password = passwordInput.value.trim();


    clearInputState(emailInput);

    clearInputState(passwordInput);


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

            "Please enter a valid email address."

        );

        valid = false;

    }

    else {

        showInputSuccess(emailInput);

    }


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


    return valid;

}


/* ==========================================================
   REMOVE ERROR WHEN USER TYPES
========================================================== */

emailInput.addEventListener("input", () => {

    clearInputState(emailInput);

});

passwordInput.addEventListener("input", () => {

    clearInputState(passwordInput);

});

/* ==========================================================
   LOGIN API
========================================================== */

async function loginUser(email, password) {

    setLoading(true);

    try {

        const response = await fetch(

            `${API_URL}/login`,

            {

                method: "POST",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify({

                    email: email,

                    password: password

                })

            }

        );

        const data = await response.json();

        if (!response.ok) {

            throw new Error(

                data.detail ||

                "Invalid email or password."

            );

        }


        /* ===========================================
           SAVE USER INFORMATION
        =========================================== */

        localStorage.setItem(

            "access_token",

            data.access_token

        );

        localStorage.setItem(

            "token_type",

            data.token_type || "Bearer"

        );

        localStorage.setItem(

    "email",

    email

);

localStorage.setItem(

    "username",

    email.split("@")[0]

);


        showToast(

            "Login successful!",

            "success"

        );


        setTimeout(() => {

            window.location.href =

                "/dashboard.html";

        }, 1200);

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
   LOGIN FORM SUBMIT
========================================================== */

loginForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    if (!validateForm()) {

        return;

    }

    const email = emailInput.value.trim();

    const password = passwordInput.value.trim();

    await loginUser(

        email,

        password

    );

});

/* ==========================================================
   AUTO FOCUS
========================================================== */

window.addEventListener("load", () => {

    emailInput.focus();

});


/* ==========================================================
   ENTER KEY SUPPORT
========================================================== */

passwordInput.addEventListener("keypress", function (event) {

    if (event.key === "Enter") {

        event.preventDefault();

        loginForm.requestSubmit();

    }

});


/* ==========================================================
   PASSWORD SHOW / HIDE
========================================================== */

const passwordBox = passwordInput.parentElement;

const togglePassword = document.createElement("i");

togglePassword.className = "ri-eye-line password-toggle";

passwordBox.appendChild(togglePassword);

togglePassword.addEventListener("click", () => {

    if (passwordInput.type === "password") {

        passwordInput.type = "text";

        togglePassword.classList.remove("ri-eye-line");

        togglePassword.classList.add("ri-eye-off-line");

    }

    else {

        passwordInput.type = "password";

        togglePassword.classList.remove("ri-eye-off-line");

        togglePassword.classList.add("ri-eye-line");

    }

});


/* ==========================================================
   CLEAR INPUT ERRORS WHILE TYPING
========================================================== */

[emailInput, passwordInput].forEach(input => {

    input.addEventListener("input", () => {

        clearInputState(input);

    });

});


/* ==========================================================
   LOGOUT FUNCTION
========================================================== */

function logout() {

    localStorage.removeItem("access_token");

    localStorage.removeItem("token_type");

    localStorage.removeItem("username");

    localStorage.removeItem("email");

    window.location.href = "/login.html";

}

/* ==========================================================
   AUTHENTICATION HELPERS
========================================================== */

/**
 * Returns the stored JWT token.
 */
function getToken() {

    return localStorage.getItem("access_token");

}


/**
 * Returns true if the user is logged in.
 */
function isAuthenticated() {

    return !!getToken();

}


/**
 * Returns Authorization header.
 */
function getAuthHeaders() {

    const token = getToken();

    return {

        "Content-Type": "application/json",

        "Authorization": `Bearer ${token}`

    };

}


/* ==========================================================
   SESSION VALIDATION
========================================================== */

async function validateSession() {

    const token = getToken();

    if (!token) {

        return false;

    }

    try {

        const response = await fetch(

            `${API_URL}/history`,

            {

                headers: {

                    "Authorization": `Bearer ${token}`

                }

            }

        );

        if (response.status === 401) {

            logout();

            return false;

        }

        return true;

    }

    catch (error) {

        console.error(

            "Session validation failed:",

            error

        );

        return false;

    }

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

        "Connection restored.",

        "success"

    );

});


/* ==========================================================
   GLOBAL FETCH HELPER
========================================================== */

async function apiRequest(url, options = {}) {

    try {

        const response = await fetch(url, options);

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

        console.error(error);

        throw error;

    }

}


/* ==========================================================
   PAGE INITIALIZATION
========================================================== */

(async function () {

    console.log(

        "SevaSetu AI Login Initialized"

    );

    if (isAuthenticated()) {

        await validateSession();

    }

})();