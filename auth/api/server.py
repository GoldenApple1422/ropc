"""Simple MovieDB API

Run with: python server.py
"""
from flask import Flask, request, jsonify, make_response
from werkzeug.middleware.proxy_fix import ProxyFix
from auth import verify_access_token

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app)
app.logger.setLevel('DEBUG')
MOVIES = [
        {"id": 1, "uid": 1, "title": "Nausicaä of the Valley of the Wind", "year": 1984},
        {"id": 2, "uid": 1, "title": "Castle in the Sky", "year": 1986},
        {"id": 3, "uid": 1, "title": "My Neighbor Totoro", "year": 1988},
        {"id": 4, "uid": 2, "title": "Grave of the Fireflies", "year": 1988},
        {"id": 5, "uid": 1, "title": "Kiki's Delivery Service", "year": 1989},
    ]


@app.route('/movies', methods=['GET'])
def get_movies():
    auth_header = request.headers.get('Authorization')

    if not auth_header:
        return make_response(jsonify({'error': 'Missing Authorization Header'}), 400)

    if 'Bearer' not in auth_header:
        return make_response(jsonify({'error': 'Invalid Authorization Header'}), 400)

    access_token = auth_header[7:]
    verified_token = verify_access_token(access_token)
    if not verified_token:
        return make_response(jsonify({'error': 'Access Token is Invalid'}), 401)
    app.logger.debug("Verified token: " + str(verified_token))
    
    uid = verified_token.get('uid')
    movies = [m for m in MOVIES if m.get('uid') == uid]

    return make_response(jsonify({'results': movies}))

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000, debug=True)
