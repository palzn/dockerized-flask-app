from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Hello DevOps! 🚀</h1><p>This is Pallavi Nagaraj DevOps Project!</p>'

@app.route('/health')
def health():
    return '<h1>App is Healthy! ✅</h1>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)