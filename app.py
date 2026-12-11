from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    initial_time = datetime.now().strftime("%I:%M:%S %p")
    return render_template("index.html", initial_time=initial_time)

if __name__ == "__main__":
    app.run(debug=True)

