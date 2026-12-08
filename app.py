from flask import Flask, render_template, request

app = Flask("my-app")


@app.route("/")
def home():
    return render_template("form.html")


@app.route("/greet", methods=["POST"])
def greet():
    username = request.form["username"]
    return f"Привет, {username}!"


if __name__ == "__main__":
    app.run()
