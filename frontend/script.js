// ==========================================
// SevaSetu AI Landing Page
// ==========================================

// Smooth scrolling
document.querySelectorAll('a[href^="#"]').forEach(anchor => {

    anchor.addEventListener("click", function(e){

        e.preventDefault();

        const target = document.querySelector(this.getAttribute("href"));

        if(target){

            target.scrollIntoView({

                behavior:"smooth"

            });

        }

    });

});


// Login button
const loginBtn = document.querySelector(".primary-btn");

if(loginBtn){

    loginBtn.addEventListener("click", function(){

        window.location.href="/login";

    });

}


// Get Started button
const getStartedBtn=document.querySelector(".get-started-btn");

if(getStartedBtn){

    getStartedBtn.addEventListener("click",function(){

        window.location.href="/login";

    });

}


// Register button
const registerBtn=document.querySelector(".register-btn");

if(registerBtn){

    registerBtn.addEventListener("click",function(){

        window.location.href="/register";

    });

}


// Navbar Shadow
window.addEventListener("scroll",()=>{

    const navbar=document.querySelector("header");

    if(!navbar) return;

    if(window.scrollY>30){

        navbar.classList.add("scrolled");

    }

    else{

        navbar.classList.remove("scrolled");

    }

});

console.log("Landing Page Loaded");