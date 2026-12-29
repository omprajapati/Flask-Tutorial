from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
  return "Home Page"

@app.route("/users")
def users():
  return "All Users Page"

@app.route("/user/<user>")
def user(user):
  return f"User Page For: {user}"

@app.route("/student/<name>/<course>")
def student(name, course):
  return f"Student: {name} is having course: {course}"

@app.route("/about")
def about():
  return "About Page"

if __name__ == "__main__":
  app.run(debug=True)