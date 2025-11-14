// Simple vanilla JS client for Resource Owner Password Credentials demo
// - POST /auth/login with username/password to get access_token
// - Use Authorization: Bearer <token> to call /movies

function setStatus(text, err = false) {
  const el = document.querySelector('#status');
  el.textContent = text;
  el.style.color = err ? '#b91c1c' : '';
}

function saveToken(token) {
  sessionStorage.setItem('access_token', token);
  document.querySelector('#token').textContent = token || '';
}

function getToken() {
  return sessionStorage.getItem('access_token') || null;
}

async function doLogin(ev) {
  ev && ev.preventDefault();
  setStatus('Logging in...');
  const user = document.querySelector('#username').value.trim();
  const pass = document.querySelector('#password').value;

  if (!user || !pass) {
    setStatus('Username and password required', true);
    return;
  }

  try {
    const res = await fetch('/auth', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username: user, password: pass }),
    });

    const data = await res.json();
    if (!res.ok) {
      setStatus(data.message || data.error || 'Login failed', true);
      //To Do : Clear saved access token
      saveToken(null)
      return;
    }

    //To Do : Save the access token
    saveToken(data.access_token);
    setStatus('Login successful');
  } catch (err) {
    saveToken(null);
    setStatus('Network error during login', true);
    console.error(err);
  }
}

async function callMovies() {
  setStatus('Fetching movies...');
  //To Do: Get the saved access token
  token = getToken();
  try {
    const res = await fetch('/movies', {headers: { 'Authorization': 'Bearer '+token}});
    //To Do: Add Authorization header with Bearer token

    if (res.status === 401) {
      setStatus('Access denied. Token invalid or expired', true);
      return;
    }
    const data = await res.json();
    if (!res.ok) {
      setStatus(data.message || 'Failed to fetch movies', true);
      return;
    }

    renderMovies(data.results || []);
    setStatus('Fetched movies');
  } catch (err) {
    setStatus('Network error when calling movies', true);
    console.error(err);
  }
}

function renderMovies(list) {
  const ul = document.querySelector('#movies');
  ul.innerHTML = '';
  if (list.length === 0) {
    ul.innerHTML = '<li class="movie-item small">No movies returned</li>';
    return;
  }
  list.forEach((m) => {
    const li = document.createElement('li');
    li.className = 'movie-item';
    li.textContent = m.title || JSON.stringify(m);
    ul.appendChild(li);
  });
}

function logout() {
  saveToken(null);
  setStatus('Logged out');
}

function init() {
  document.querySelector('#loginForm').addEventListener('submit', doLogin);
  document.querySelector('#btnMovies').addEventListener('click', callMovies);
  document.querySelector('#btnLogout').addEventListener('click', logout);
  const token = getToken();
  document.querySelector('#token').textContent = token || '';
  if (token) {
    setStatus('Loaded saved access token');
  }
}

window.addEventListener('DOMContentLoaded', init);
