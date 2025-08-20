from flask import Flask, render_template, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', title='Live Time Display')

@app.get('/api/time')
def api_time():
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    return jsonify({'time': now})

if __name__ == '__main__':
    app.run(debug=True)
