from flask import Flask, render_template, request
from main import normalize, compare_assignments, highlight_matches

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html", results=None)


@app.route("/analyze", methods=["POST"])
def analyze():

    files = request.files.getlist("assignments")

    assignments = {}
    errors = []

    for file in files:

        name = file.filename

        if not name.lower().endswith(".txt"):
            errors.append(name + " - Invalid file type")
            continue

        if name in assignments:
            errors.append(name + " - Duplicate filename")
            continue

        try:
            content = file.read().decode("utf-8-sig")
        except UnicodeError:
            errors.append(name + " - Unable to read file")
            continue

        words = normalize(content)

        if len(words) < 10:
            errors.append(name + " - Insufficient content")
        else:
            assignments[name] = words

    results = compare_assignments(assignments)
    high = 0
    medium = 0
    low = 0

    for phrase_score, word_score, name1, name2 in results:

        if phrase_score >= 80:
            high += 1

        elif phrase_score >= 50:
            medium += 1

        else:
            low += 1
    matches = []

    for phrase_score, word_score, name1, name2 in results:

        text1, text2 = highlight_matches(
            assignments[name1], assignments[name2]
        )

        for word, matched in text1:
            if matched:
                matches.append((name1, name2, text1, text2))
                break
    return render_template(
    "index.html",
    results=results,
    matches=matches,
    total=len(files),
    valid=len(assignments),
    errors=errors,
    high=high,
    medium=medium,
    low=low
    )

if __name__ == "__main__":
    app.run()