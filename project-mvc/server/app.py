from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "status": "success",
        "message": "Backend Server Sistem Klinik Berjalan"
    }

if __name__ == "__main__":
    app.run(debug=True)