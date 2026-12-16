
from flask import Flask
import os

app = Flask(__name__)

DATA_DIR = "/app/data"
FILE_PATH = os.path.join(DATA_DIR, "counter.txt")

os.makedirs(DATA_DIR, exist_ok=True)


@app.route("/")
def home():
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r") as file:
            count = int(file.read())
    else:
        count = 0

    count += 1

    with open(FILE_PATH, "w") as file:
        file.write(str(count))

    return f"""
    <html>
        <head>
            <title>Docker Volume Project</title>
        </head>
        <body style="text-align:center; font-family:Arial;">
            <h1>Welcome to Docker Volumes!</h1>
            <h2>Persistent Visitor Counter</h2>
            <h1>Total Visits: {count}</h1>
            <p>Data is stored in a Docker Volume.</p>
        </body>
    </html>
    """


@app.route("/health")
def health():
    return {"status": "healthy"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
