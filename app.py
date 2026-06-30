from flask import Flask, render_template, request

# from services.(name of the)service import (function name)
from services.palindrome_service import palindrome

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/the-app", methods=["GET", "POST"])
def the_app():
    palindrome_result = None
    processed_word = ""
    word = ""

    word = request.form.get("word", "")

    processed_word = word.strip().lower()

    palindrome_result = palindrome(word)

    if request.method == "POST":
        word = request.form.get("word", "")
        processed_word = word.strip().lower()
        palindrome_result = palindrome(word)

    return render_template(
        "the-app.html",
        processed_word=processed_word,
        palindrome_result=palindrome_result,
        word=word,
    )


@app.route("/the-code")
def the_code():
    return render_template("the-code.html")


# @app.route("/the-repo")
# def the_repo():
#     return render_template("url de github")


if __name__ == "__main__":
    app.run(debug=True)
