from flask import Flask, request, jsonify
from flask_cors import CORS
from estnltk import Text

app = Flask(__name__)
CORS(app)  # lubab Apps Script veebilehe fetch'i

@app.route('/check_text', methods=['POST'])
def check_text():
    data = request.get_json()
    text = data.get('text', '')

    words = text.split()
    vigased = []

    for w in words:
        t = Text(w)
        if not t.words:  # kui EstNLTK ei tunne sõna
            vigased.append(w)

    return jsonify(vigased)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)