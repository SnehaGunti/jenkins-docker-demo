from flask import Flask
app = Flask(__name__)

@app.get("/")
def home():
    return "Hello from Flask deployed by Jenkins + Docker!", 200

if __name__ == "__main__":
    # IMPORTANT: bind to 0.0.0.0 so Docker can expose it
    app.run(host="0.0.0.0", port=5000)
