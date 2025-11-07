
import os
from flask import Flask, request, jsonify
import requests
from dotenv import load_dotenv
from flask_cors import CORS

load_dotenv()

app = Flask(__name__)
CORS(app)  # Allow all origins by default; restrict in production if needed

NAMECHEAP_API_USER = os.getenv('NAMECHEAP_API_USER')
NAMECHEAP_API_KEY = os.getenv('NAMECHEAP_API_KEY')
NAMECHEAP_USERNAME = os.getenv('NAMECHEAP_USERNAME')
NAMECHEAP_CLIENT_IP = os.getenv('NAMECHEAP_CLIENT_IP')  # Must be whitelisted in Namecheap panel

@app.route('/api/claim-domain', methods=['POST'])
def claim_domain():
    data = request.get_json()
    domain = data.get('domain')
    email = data.get('email')
    if not domain or not email:
        return jsonify({'error': 'Missing domain or email'}), 400

    # Example: Check domain availability (Namecheap API)
    api_url = 'https://api.namecheap.com/xml.response'
    params = {
        'ApiUser': NAMECHEAP_API_USER,
        'ApiKey': NAMECHEAP_API_KEY,
        'UserName': NAMECHEAP_USERNAME,
        'ClientIp': NAMECHEAP_CLIENT_IP,
        'Command': 'namecheap.domains.check',
        'DomainList': domain
    }
    resp = requests.get(api_url, params=params)
    if resp.status_code != 200 or '<Available>true</Available>' not in resp.text:
        return jsonify({'error': 'Domain not available or Namecheap error'}), 400

    # TODO: Register domain (see Namecheap API docs for full registration call)
    # ...
    # For demo, just return success
    return jsonify({'success': True, 'message': 'Domain is available and can be registered.'})

if __name__ == '__main__':
    app.run(debug=True)
