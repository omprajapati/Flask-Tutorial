from flask import Flask
from uuid import UUID

app = Flask(__name__)

@app.route("/")
def home():
  return "Home Page"
# path converter
# file
@app.route("/files/<path:file_path>")
def files(file_path):
  return f"File: {file_path}"

# UUID Converter
# Unique User ID
@app.route("/student/<uuid:user_id>")
def student(user_id):
  return f"User ID: {str(user_id)}"

@app.route("/price/<string:amount>")
def price(amount):
  return f"Price: {amount}"

if __name__ == "__main__":
  app.run(debug=True)