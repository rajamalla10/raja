from flask import Flask, jsonify

app = Flask(__name__)

# Student information
students = [
    {"id": 1, "name": "ravi", "branch": "cse"},
    {"id": 2, "name": "sita", "branch": "ece"},
    {"id": 3, "name": "kiran", "branch": "it"}
]

# Web service
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/')
def home():
    return "welcome to student web service"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
