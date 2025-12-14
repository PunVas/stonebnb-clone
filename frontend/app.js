const API_URL = "http://localhost:8000";

// Auth Helpers
function getToken() {
    return localStorage.getItem("token");
}

function setToken(token) {
    localStorage.setItem("token", token);
}

function removeToken() {
    localStorage.removeItem("token");
}

function isLoggedIn() {
    return !!getToken();
}

function updateNav() {
    const nav = document.getElementById("main-nav");
    if (!nav) return;

    if (isLoggedIn()) {
        nav.innerHTML = `
            <a href="index.html">Homes</a>
            <a href="bookings.html">My Bookings</a>
            <a href="#" onclick="logout()">Logout</a>
        `;
    } else {
        nav.innerHTML = `
            <a href="index.html">Homes</a>
            <a href="login.html">Login / Signup</a>
        `;
    }
}

function logout() {
    removeToken();
    window.location.href = "index.html";
}

// Global Headers
function getHeaders() {
    const headers = {
        "Content-Type": "application/json"
    };
    const token = getToken();
    if (token) {
        headers["Authorization"] = `Bearer ${token}`;
    }
    return headers;
}

// Utility to fetch and display errors
async function apiCall(endpoint, options = {}) {
    options.headers = { ...getHeaders(), ...options.headers };

    // If sending FormData, let browser set Content-Type header with boundary
    // by removing the default application/json header
    if (options.body instanceof FormData) {
        delete options.headers["Content-Type"];
    }

    const response = await fetch(`${API_URL}${endpoint}`, options);

    if (response.status === 401) {
        removeToken();
        window.location.href = "login.html";
        return null; // Stop processing
    }

    if (!response.ok) {
        const data = await response.json();
        throw new Error(data.detail || "Something went wrong");
    }
    return response.json();
}

// Initialize
document.addEventListener("DOMContentLoaded", () => {
    updateNav();
});
