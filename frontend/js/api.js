const API_URL = 'http://localhost:8000/api';

// Create Axios Instance
// Note: Since we are using vanilla JS without bundlers, we assume axios is loaded via CDN in HTML
const api = axios.create({
    baseURL: API_URL
});

// Add Token Interceptor
api.interceptors.request.use(config => {
    const token = localStorage.getItem('token');
    if (token) {
        config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
});

// Handle 401
api.interceptors.response.use(response => response, error => {
    if (error.response && error.response.status === 401) {
        // Only redirect if not already on auth pages
        const path = window.location.pathname;
        if (!path.includes('login.html') && !path.includes('signup.html')) {
            window.location.href = 'login.html';
        }
    }
    return Promise.reject(error);
});

function logout() {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    window.location.href = 'login.html';
}
