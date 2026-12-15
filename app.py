
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Docker Project</title>
        </head>
        <body style="text-align:center; font-family:Arial;">
            <h1>Welcome to Docker!</h1>
            <h2>My First Containerized Application</h2>
            <p>Application is running inside a Docker container.</p>
        </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
