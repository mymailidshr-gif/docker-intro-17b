from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Docker v2"

@app.route("/contact")
def contact():
    return "Contact page"

app.run(host="0.0.0.0", port=5000)
# Docker Introduction Practice - Batch 17B
