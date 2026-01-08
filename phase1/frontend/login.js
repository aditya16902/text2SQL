// API Configuration - automatically detects environment
const API_BASE_URL = window.location.hostname === 'localhost' 
    ? 'http://localhost:8080'
    : `http://${window.location.hostname}:8080`;

console.log('API Base URL:', API_BASE_URL);

// Check if already logged in
window.addEventListener('DOMContentLoaded', () => {
    const credentials = sessionStorage.getItem('userCredentials');
    if (credentials) {
        window.location.href = 'app.html';
    }
});

// Login Handler
document.getElementById('loginForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const loginError = document.getElementById('loginError');
    loginError.style.display = 'none';
    
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    
    const submitBtn = e.target.querySelector('button[type="submit"]');
    submitBtn.disabled = true;
    submitBtn.textContent = 'Logging in...';
    
    try {
        const response = await fetch(`${API_BASE_URL}/api/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ username, password })
        });
        
        const data = await response.json();
        
        if (data.success) {
            // Store credentials
            sessionStorage.setItem('userCredentials', JSON.stringify({
                username,
                password,
                team: data.team,
                database: data.database
            }));
            
            // Redirect to app
            window.location.href = 'app.html';
        } else {
            loginError.textContent = data.message || 'Login failed';
            loginError.style.display = 'block';
            submitBtn.disabled = false;
            submitBtn.textContent = 'Login';
        }
    } catch (error) {
        console.error('Login error:', error);
        loginError.textContent = `Connection error. Backend should be at ${API_BASE_URL}`;
        loginError.style.display = 'block';
        submitBtn.disabled = false;
        submitBtn.textContent = 'Login';
    }
});
