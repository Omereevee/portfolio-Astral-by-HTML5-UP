from flask import Flask, render_template

app = Flask(__name__)


def bold(function):
    def wrapper_function():
        return f"<b>{function}</b>"
    return wrapper_function

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == "__main__":
    app.run(debug=True,port=5000)