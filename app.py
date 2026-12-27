
from flask import Flask, render_template, request

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Increment operation
@app.route("/increment", methods=["POST"])
def increment():
    try:
        num = int(request.form["num"])

        # Increment the number
        result = num + 1

        return render_template(
            "index.html",
            result=result,
            num=num
        )

    except ValueError:
        return render_template(
            "index.html",
            error="Please enter a valid whole number."
        )

if __name__ == "__main__":
    app.run(debug=True)
