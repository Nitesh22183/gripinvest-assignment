from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app) # Allows frontend to talk to backend

@app.route('/submit', methods=['POST'])
def submit():
    data = request.json
    return jsonify({"status": "success", "message": f"Received data for {data['name']}"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
