from flask import Flask, send_from_directory, request, jsonify
import os
import webbrowser
from threading import Timer

app = Flask(__name__, static_folder='.', static_url_path='')

@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def serve_file(path):
    if os.path.exists(path):
        return send_from_directory('.', path)
    return "File not found", 404

# A placeholder backend API endpoint for future Gemini integration
@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    prompt = data.get('prompt', '')
    # Example response
    return jsonify({"response": "Backend received: " + prompt, "status": "success"})

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")

if __name__ == '__main__':
    print("Starting ScienceLab Presentation Server...")
    Timer(1.25, open_browser).start()
    app.run(port=5000, debug=False)
