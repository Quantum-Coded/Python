from flask import Flask, jsonify, render_template

app = Flask(__name__)

# HTML route (renders your demo.html from templates/)
@app.route("/")
def index():
    return render_template("demo.html")

# JSON API route (for your MERN guys)
@app.route("/api/hello", methods=["GET"])
def hello_world():
    return jsonify({"message": "Hello World"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
