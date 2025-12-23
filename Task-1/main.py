from flask import Flask, request, session, redirect, url_for, render_template_string
import random

app = Flask(__name__)
app.secret_key = "hangman_secret_key"

WORDS = ["python", "flask", "random", "string", "coding","uma","sunlight","universe","family","friends","movies","songs"]
MAX_ATTEMPTS = 6

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Hangman Game</title>
    <style>
        body { font-family: Arial; text-align: center; margin-top: 50px; }
        .word { font-size: 30px; letter-spacing: 10px; }
        .msg { font-size: 18px; margin: 15px; }
        input { font-size: 16px; padding: 5px; }
        button { font-size: 16px; padding: 5px 10px; }
    </style>
</head>
<body>

<h1>Hangman Game</h1>

<p class="word">{{ display_word }}</p>

<p>Incorrect Attempts: {{ attempts }} / {{ max_attempts }}</p>
<p>Guessed Letters: {{ guessed }}</p>

{% if message %}
    <p class="msg"><strong>{{ message }}</strong></p>
    <form method="post" action="/reset">
        <button type="submit">Play Again</button>
    </form>
{% else %}
    <form method="post">
        <input type="text" name="letter" maxlength="1" required autofocus>
        <button type="submit">Guess</button>
    </form>
{% endif %}

</body>
</html>
"""

def start_game():
    session["word"] = random.choice(WORDS)
    session["guessed"] = []
    session["attempts"] = 0

@app.route("/", methods=["GET", "POST"])
def index():
    if "word" not in session:
        start_game()

    word = session["word"]
    guessed = session["guessed"]
    attempts = session["attempts"]
    message = ""

    if request.method == "POST":
        letter = request.form["letter"].lower()

        if letter.isalpha() and letter not in guessed:
            guessed.append(letter)
            if letter not in word:
                attempts += 1

        session["guessed"] = guessed
        session["attempts"] = attempts

    display_word = " ".join([c if c in guessed else "_" for c in word])

    if "_" not in display_word:
        message = "🎉 You Win! The word was: " + word
    elif attempts >= MAX_ATTEMPTS:
        message = "💀 You Lost! The word was: " + word

    return render_template_string(
        HTML,
        display_word=display_word,
        guessed=", ".join(guessed),
        attempts=attempts,
        max_attempts=MAX_ATTEMPTS,
        message=message
    )

@app.route("/reset", methods=["POST"])
def reset():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
