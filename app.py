from flask import Flask
from config import DEBUG, PORT
from routes.student_routes import student_bp

app = Flask(__name__)
app.register_blueprint(student_bp)

@app.route("/")
def home():
    return "Student API is running. Go to /students."

if __name__ == "__main__":
    app.run(debug=DEBUG, port=PORT)
