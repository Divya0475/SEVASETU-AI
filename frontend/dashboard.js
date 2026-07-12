// ============================================================
// SevaSetu AI Dashboard
// Part 1 : Authentication & Initialization
// ============================================================


// ============================================================
// API CONFIGURATION
// ============================================================

const API_BASE_URL = window.location.origin;

const CHAT_API = `${API_BASE_URL}/chat`;

const HISTORY_API = `${API_BASE_URL}/history`;


// ============================================================
// AUTHENTICATION
// ============================================================

const TOKEN_KEY = "access_token";

const EMAIL_KEY = "email";


// ============================================================
// TOKEN HELPERS
// ============================================================

function getToken() {

    return localStorage.getItem(TOKEN_KEY);

}

function isLoggedIn() {

    return getToken() !== null;

}

function getHeaders() {

    return {

        "Content-Type": "application/json",

        "Authorization": `Bearer ${getToken()}`

    };

}


// ============================================================
// LOGIN CHECK
// ============================================================

if (!isLoggedIn()) {

    window.location.href = "/login";

}


// ============================================================
// CURRENT USER
// ============================================================

const currentUser =

    localStorage.getItem(EMAIL_KEY) ||

    "Guest";


console.log("====================================");

console.log("SevaSetu AI Dashboard");

console.log("Current User :", currentUser);

console.log("====================================");

// ============================================================
// Part 2 : DOM Elements
// ============================================================

const chatContainer =
    document.getElementById("chat-container");

const welcomeScreen =
    document.getElementById("welcome-screen");

const typingIndicator =
    document.getElementById("typing-indicator");

const questionInput =
    document.getElementById("question");

const sendButton =
    document.getElementById("send-btn");

const newChatButton =
    document.getElementById("new-chat-btn");

const historyContainer =
    document.getElementById("chat-history");

const searchInput =
    document.getElementById("search-chat");

const logoutButton =
    document.getElementById("logout-btn");


// ============================================================
// Part 2 : Application State
// ============================================================

let chats = [];

let currentChat = null;

let isTyping = false;

let isSending = false;


// ============================================================
// Welcome Message
// ============================================================

const DEFAULT_WELCOME = `👋 Welcome to SevaSetu AI

Ask me anything about:

• Government Schemes
• Eligibility
• Required Documents
• Application Process
• Benefits
• Subsidies
• Farmer Schemes
• Women Welfare
• Student Scholarships

Type your question below to begin.
`;


// ============================================================
// Initialize Welcome Screen
// ============================================================

function initializeWelcome() {

    if (!welcomeScreen) return;

    welcomeScreen.innerHTML = `

        <div class="welcome-content">

            <h2>Welcome to SevaSetu AI</h2>

            <p>
                Your AI-powered Government Scheme Assistant
            </p>

        </div>

    `;

}


// ============================================================
// Auto Resize Textarea
// ============================================================

function autoResizeTextarea() {

    if (!questionInput) return;

    questionInput.style.height = "auto";

    questionInput.style.height =
        Math.min(
            questionInput.scrollHeight,
            180
        ) + "px";

}


// ============================================================
// Event Listeners
// ============================================================

questionInput?.addEventListener(

    "input",

    autoResizeTextarea

);


questionInput?.addEventListener(

    "keydown",

    function(event){

        if(

            event.key==="Enter" &&

            !event.shiftKey

        ){

            event.preventDefault();

            sendQuestion();

        }

    }

);


sendButton?.addEventListener(

    "click",

    function(){

        sendQuestion();

    }

);


newChatButton?.addEventListener(

    "click",

    createNewChat

);


logoutButton?.addEventListener(

    "click",

    logout

);


// ============================================================
// Initial UI Setup
// ============================================================

initializeWelcome();

autoResizeTextarea();

console.log("DOM Loaded Successfully");

// ============================================================
// Part 3 : Utility Functions
// ============================================================


// ============================================================
// Escape HTML
// ============================================================

function escapeHTML(text) {

    if (!text) return "";

    return text
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#039;");

}


// ============================================================
// Scroll Chat
// ============================================================

function scrollToBottom() {

    if (!chatContainer) return;

    chatContainer.scrollTop =
        chatContainer.scrollHeight;

}


// ============================================================
// Typing Indicator
// ============================================================

function showTyping() {

    if (!typingIndicator) return;

    isTyping = true;

    typingIndicator.classList.remove("hidden");

}

function hideTyping() {

    if (!typingIndicator) return;

    isTyping = false;

    typingIndicator.classList.add("hidden");

}


// ============================================================
// Clear Question Box
// ============================================================

function clearQuestion() {

    if (!questionInput) return;

    questionInput.value = "";

    autoResizeTextarea();

}


// ============================================================
// Toast Notification
// ============================================================

function showToast(message, type = "success") {

    const toast = document.createElement("div");

    toast.className = "toast";

    toast.innerHTML = message;

    if (type === "error") {

        toast.style.background = "#DC2626";

    }

    else {

        toast.style.background = "#16A34A";

    }

    document.body.appendChild(toast);

    setTimeout(() => {

        toast.classList.add("show");

    }, 100);

    setTimeout(() => {

        toast.classList.remove("show");

        setTimeout(() => {

            toast.remove();

        }, 300);

    }, 2500);

}


// ============================================================
// Send Button Loading
// ============================================================

function setLoading(state) {

    if (!sendButton) return;

    if (state) {

        sendButton.disabled = true;

        sendButton.innerHTML = `

            <span class="loader"></span>

            Sending...

        `;

    }

    else {

        sendButton.disabled = false;

        sendButton.innerHTML = `

            <i class="ri-send-plane-fill"></i>

        `;

    }

}


// ============================================================
// Chat Title Generator
// ============================================================

function generateChatTitle(question) {

    if (!question) return "New Chat";

    if (question.length <= 40)

        return question;

    return question.substring(0, 40) + "...";

}


// ============================================================
// Date Formatter
// ============================================================

function formatDate(dateString) {

    if (!dateString)

        return "";

    const date = new Date(dateString);

    return date.toLocaleString();

}


// ============================================================
// Remove Welcome Screen
// ============================================================

function hideWelcome() {

    if (!welcomeScreen) return;

    welcomeScreen.classList.add("hidden");

}


// ============================================================
// Empty Chat Container
// ============================================================

function clearChatWindow() {

    if (!chatContainer) return;

    chatContainer.innerHTML = "";

}


// ============================================================
// Console
// ============================================================

console.log("Utility Functions Loaded");

// ============================================================
// Part 4 : Chat History
// ============================================================


// ============================================================
// Load Chat History
// ============================================================

async function loadChatHistory() {

    try {

        const response = await fetch(

            HISTORY_API,

            {

                method: "GET",

                headers: getHeaders()

            }

        );

        if (!response.ok) {

            throw new Error("Unable to load history.");

        }

        const data = await response.json();

        chats = data.chats || [];

        renderSidebar();

    }

    catch (error) {

        console.error(error);

        chats = [];

        renderSidebar();

    }

}


// ============================================================
// Render Sidebar
// ============================================================

function renderSidebar() {

    if (!historyContainer) return;

    historyContainer.innerHTML = "";

    if (chats.length === 0) {

        historyContainer.innerHTML = `

            <div class="empty-history">

                No previous chats

            </div>

        `;

        return;

    }

    chats.forEach(chat => {

        const item = document.createElement("div");

        item.className = "chat-item";

        if (

            currentChat &&

            currentChat.id === chat.id

        ) {

            item.classList.add("active");

        }

        item.innerHTML = `

            <div class="chat-title">

                ${escapeHTML(chat.title)}

            </div>

            <div class="chat-time">

                ${formatDate(chat.created_at)}

            </div>

        `;

        item.addEventListener(

            "click",

            () => {

                loadChat(chat.id);

            }

        );

        historyContainer.appendChild(item);

    });

}


// ============================================================
// Load Selected Chat
// ============================================================

async function loadChat(chatId) {

    try {

        const response = await fetch(

            `${HISTORY_API}/${chatId}`,

            {

                headers: getHeaders()

            }

        );

        if (!response.ok) {

            throw new Error("Unable to load chat.");

        }

        currentChat = await response.json();

        renderCurrentChat();

        renderSidebar();

    }

    catch (error) {

        console.error(error);

        showToast(

            "Unable to open chat.",

            "error"

        );

    }

}


// ============================================================
// Render Current Chat
// ============================================================

function renderCurrentChat() {

    clearChatWindow();

    hideWelcome();

    if (

        !currentChat ||

        !currentChat.messages ||

        currentChat.messages.length === 0

    ) {

        return;

    }

    currentChat.messages.forEach(message => {

        appendMessage(

            message.role,

            message.content

        );

    });

    scrollToBottom();

}


// ============================================================
// Create New Chat
// ============================================================

async function createNewChat() {

    try {

        const response = await fetch(

            HISTORY_API,

            {

                method: "POST",

                headers: getHeaders(),

                body: JSON.stringify({

                    title: "New Chat",

                    messages: []

                })

            }

        );

        if (!response.ok) {

            throw new Error();

        }

        const chat = await response.json();

        await loadChatHistory();

        await loadChat(chat.id);

    }

    catch (error) {

        console.error(error);

        showToast(

            "Unable to create chat.",

            "error"

        );

    }

}


// ============================================================
// Search Chat
// ============================================================

searchInput?.addEventListener(

    "input",

    function () {

        const value =

            this.value

            .trim()

            .toLowerCase();

        document

            .querySelectorAll(".chat-item")

            .forEach(item => {

                const text =

                    item.innerText

                    .toLowerCase();

                item.style.display =

                    text.includes(value)

                    ? "block"

                    : "none";

            });

    }

);


// ============================================================
// Load History On Startup
// ============================================================

loadChatHistory();

console.log("History Module Loaded");

// ============================================================
// Part 5 : Chat Rendering & AI Chat
// ============================================================


// ============================================================
// Append Message
// ============================================================

function appendMessage(role, content, details = {}) {

    if (!chatContainer) return;

    hideWelcome();

    const row = document.createElement("div");

    row.className =
        role === "user"
        ? "message-row user"
        : "message-row bot";

    const message = document.createElement("div");

    message.className =
        role === "user"
        ? "message user"
        : "message bot";

    let html = `

        <div class="message-content">

            ${escapeHTML(content).replace(/\n/g,"<br>")}

        </div>

    `;

    // PDF Sources

    if (

        details.sources &&

        details.sources.length > 0

    ){

        html += `

        <div class="message-sources">

            <h5>Sources</h5>

            <ul>

        `;

        details.sources.forEach(source=>{

            html += `

                <li>

                    📄

                    ${source.file || source.scheme}

                    ${source.page ? `(Page ${source.page})` : ""}

                </li>

            `;

        });

        html += `

            </ul>

        </div>

        `;

    }

    // External Links

    if (

        details.external_links &&

        details.external_links.length > 0

    ){

        html += `

        <div class="message-links">

            <h5>External References</h5>

            <ul>

        `;

        details.external_links.forEach(link=>{

            html += `

            <li>

                <a

                    href="${link.link}"

                    target="_blank">

                    ${link.title}

                </a>

            </li>

            `;

        });

        html += `

            </ul>

        </div>

        `;

    }

    message.innerHTML = html;

    row.appendChild(message);

    chatContainer.appendChild(row);

    scrollToBottom();

}



// ============================================================
// Send Question
// ============================================================

async function sendQuestion() {

    if (isSending)

        return;

    const question =

        questionInput.value.trim();

    if (!question)

        return;

    isSending = true;

    setLoading(true);

    appendMessage(

        "user",

        question

    );

    clearQuestion();

    showTyping();

    try {

        const response = await fetch(

            CHAT_API,

            {

                method:"POST",

                headers:getHeaders(),

                body:JSON.stringify({

                    question:question

                })

            }

        );

        if(!response.ok){

            throw new Error(

                "Unable to contact AI."

            );

        }

        const data =

            await response.json();

        hideTyping();

        appendMessage(

            "bot",

            data.answer,

            {

                sources:

                    data.sources || [],

                external_links:

                    data.external_links || [],

                mode:

                    data.mode || "pdf"

            }

        );



        // Save chat

        const messages=[

            {

                role:"user",

                content:question

            },

            {

                role:"assistant",

                content:data.answer

            }

        ];



        if(

            currentChat &&

            currentChat.id

        ){

            await fetch(

                HISTORY_API,

                {

                    method:"POST",

                    headers:getHeaders(),

                    body:JSON.stringify({

                        chat_id:

                            currentChat.id,

                        messages:messages

                    })

                }

            );

        }

        else{

            const title=

                generateChatTitle(

                    question

                );

            const res=

                await fetch(

                    HISTORY_API,

                    {

                        method:"POST",

                        headers:getHeaders(),

                        body:JSON.stringify({

                            title:title,

                            messages:messages

                        })

                    }

                );

            if(res.ok){

                const chat=

                    await res.json();

                currentChat={

                    id:chat.id,

                    title:chat.title

                };

            }

        }

        await loadChatHistory();

    }

    catch(error){

        console.error(error);

        hideTyping();

        showToast(

            error.message,

            "error"

        );

    }

    finally{

        isSending=false;

        setLoading(false);

        questionInput.focus();

    }

}


console.log(

    "Chat Module Loaded"

);

// ============================================================
// Part 6 : Chat Actions & Final Initialization
// ============================================================


// ============================================================
// Rename Chat
// ============================================================

async function renameChat(chatId) {

    const title = prompt("Enter new chat title");

    if (!title) return;

    try {

        const response = await fetch(

            `${HISTORY_API}/${chatId}`,

            {

                method: "PUT",

                headers: getHeaders(),

                body: JSON.stringify({

                    title: title

                })

            }

        );

        if (!response.ok)

            throw new Error("Rename failed");

        showToast(

            "Chat renamed successfully."

        );

        await loadChatHistory();

    }

    catch (error) {

        console.error(error);

        showToast(

            "Unable to rename chat.",

            "error"

        );

    }

}


// ============================================================
// Delete Chat
// ============================================================

async function deleteChat(chatId) {

    const confirmDelete = confirm(

        "Delete this conversation?"

    );

    if (!confirmDelete)

        return;

    try {

        const response = await fetch(

            `${HISTORY_API}/${chatId}`,

            {

                method: "DELETE",

                headers: getHeaders()

            }

        );

        if (!response.ok)

            throw new Error();

        if (

            currentChat &&

            currentChat.id === chatId

        ) {

            currentChat = null;

            clearChatWindow();

            welcomeScreen.classList.remove("hidden");

        }

        await loadChatHistory();

        showToast(

            "Conversation deleted."

        );

    }

    catch (error) {

        console.error(error);

        showToast(

            "Delete failed.",

            "error"

        );

    }

}


// ============================================================
// Copy Last AI Response
// ============================================================

async function copyLastResponse() {

    const messages =

        document.querySelectorAll(

            ".message.bot"

        );

    if (

        messages.length === 0

    ) {

        showToast(

            "Nothing to copy.",

            "error"

        );

        return;

    }

    const last =

        messages[

            messages.length - 1

        ];

    const text =

        last.innerText;

    await navigator.clipboard.writeText(

        text

    );

    showToast(

        "Copied to clipboard."

    );

}


// ============================================================
// Regenerate Last Question
// ============================================================

async function regenerateAnswer() {

    if (

        !currentChat ||

        !currentChat.messages ||

        currentChat.messages.length === 0

    ) {

        return;

    }

    const lastQuestion =

        [...currentChat.messages]

        .reverse()

        .find(

            message =>

                message.role === "user"

        );

    if (!lastQuestion)

        return;

    questionInput.value =

        lastQuestion.content;

    sendQuestion();

}


// ============================================================
// Logout
// ============================================================

function logout() {

    const ok = confirm(

        "Logout from SevaSetu AI?"

    );

    if (!ok)

        return;

    localStorage.removeItem(

        "access_token"

    );

    localStorage.removeItem(

        "token_type"

    );

    localStorage.removeItem(

        "email"

    );

    localStorage.removeItem(

        "username"

    );

    currentChat = null;

    chats = [];

    window.location.href = "/login";

}


// ============================================================
// Application Startup
// ============================================================

async function initializeDashboard() {

    console.clear();

    console.log("===================================");

    console.log("SevaSetu AI Dashboard");

    console.log("===================================");

    initializeWelcome();

    autoResizeTextarea();

    await loadChatHistory();

    questionInput?.focus();

    console.log(

        "Dashboard Ready"

    );

}


// ============================================================
// Start Application
// ============================================================

document.addEventListener(

    "DOMContentLoaded",

    initializeDashboard

);


console.log(

    "Dashboard Loaded Successfully"

);