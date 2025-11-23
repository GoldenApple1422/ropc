"""Simple mock login backend using Flask

- POST /login accepts form data 'username' and 'password'
- Responds with JSON { success: true } on valid credentials
- Otherwise returns 401 with { success: false, message: '...' }

Run with: python server.py
"""
from flask import Flask, request, jsonify, make_response
from werkzeug.middleware.proxy_fix import ProxyFix
from auth import generate_access_token

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app)
app.logger.setLevel('DEBUG')
# In-memory user store (mock)
USERS = {
    'miyazaki': {
        'uid' : 1,
        'password' : 'totoro'
    },
    'takahata': {
        'uid' : 2,
        'password' : 'tanuki'
    }
}

@app.route('/auth', methods=['POST'])
def login():
    # accept JSON or form data
    data = request.get_json(silent=True) or request.form or {}
    username = (data.get('username') or '').strip()
    password = data.get('password') or ''
    app.logger.debug(f"Login attempt: username='{username}' password='{password}'")

    if not username or not password:
        return make_response(jsonify({'success': False, 'message': 'Missing username or password'}), 400)

    valid_credentials = (USERS.get(username).get('password') == password)
    if not valid_credentials:
        return make_response(jsonify({'success': False, 'message': 'Invalid Credentials'}), 401)

    access_token = generate_access_token(USERS.get(username).get('uid')) # To Do: Generate JWT access token and return in response.
    return make_response(jsonify({'access_token': access_token, 'token_type': 'JWT'}))

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000, debug=True)
