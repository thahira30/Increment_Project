
from flask import Flask, render_template, request

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html", num="", result=None, error=None)

# Increment operation
@app.route("/increment", methods=["POST"])
def increment():
    try:
        num = int(request.form.get("num", ""))

        result = num + 1

        return render_template(
            "index.html",
            num=num,
            result=result,
            error=None
        )

    except ValueError:
        return render_template(
            "index.html",
            num=request.form.get("num", ""),
            result=None,
            error="Please enter a valid whole number."
        )

if __name__ == "__main__":
    app.run(debug=True)
