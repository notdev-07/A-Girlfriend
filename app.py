from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    title = None
    description = None

    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")

    return render_template(
        "index.html",
        title=title,
        description=description
    )

if __name__ == "__main__":
    app.run(debug=True)
