from flask import Flask, render_template, request
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("signup.html")


@app.route("/signup", methods=["POST"])
def signup():
    name = request.form["name"]
    phone = request.form["phone"]
    email = request.form["email"]
    password = request.form["password"]
    re_password = request.form["re_password"]

    if password != re_password:
        return "Password and Re-enter Password do not match!"

    return f"""
    <h2>Signup Successful!</h2>
    <h3>Welcome {name}</h3>
    <p>Phone: {phone}</p>
    <p>Email: {email}</p>
    """


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
