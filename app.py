from flask import Flask, render_template, request, redirect
from database import create_table, insert_url, get_original_url
from shortener import generate_short_code

app = Flask(__name__)

create_table()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/shorten", methods=["POST"])
def shorten():

    original_url = request.form["url"]

    short_code = generate_short_code()

    insert_url(original_url, short_code)

    short_url = request.host_url + short_code

    return f"""
    <h2>URL Shortened Successfully!</h2>

    <p><b>Original URL:</b> {original_url}</p>

    <p><b>Short URL:</b>
    <a href="{short_url}">
        {short_url}
    </a></p>

    <br>

    <a href="/">Create Another</a>
    """


@app.route("/<short_code>")
def redirect_to_url(short_code):

    original_url = get_original_url(short_code)

    if original_url:
        return redirect(original_url)

    return "<h2>URL Not Found!</h2>"


if __name__ == "__main__":
    app.run(debug=True)