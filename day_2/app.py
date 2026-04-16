from flask import Flask
app = Flask(__name__)

@app.route('/')#on this route, this function will be executed
def home():
    return "Hello, World!"
if __name__ == '__main__':
    app.run(debug=True) 