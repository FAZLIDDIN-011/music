# main.py
from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    data = request.get_json()
    search_term = data.get('term', '')
    
    if not search_term:
        return jsonify({'error': 'Qidiruv so\'zi kiritilmagan'}), 400
    
    try:
        # iTunes API ga so'rov yuborish
        url = f"https://itunes.apple.com/search?term={search_term}&limit=25"
        response = requests.get(url)
        result = response.json()
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)