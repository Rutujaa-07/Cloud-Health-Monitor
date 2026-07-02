from flask import Flask, jsonify, render_template
from monitor import get_stats

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/data')
def data():
    return jsonify(get_stats())

if __name__ == '__main__':
    print("---SERVER IS STARTING---")
    app.run(debug=True)