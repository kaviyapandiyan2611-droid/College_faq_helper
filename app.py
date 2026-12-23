
from flask import Flask, render_template, request

app = Flask(__name__)


def load_faqs():
    with open("faq.md", "r", encoding="utf-8") as file:
        content = file.read()

    faqs = []
    sections = content.split("## ")

    for section in sections[1:]:
        lines = section.strip().split("\n", 1)

        question = lines[0].strip()
        answer = lines[1].strip() if len(lines) > 1 else ""

        faqs.append({
            "question": question,
            "answer": answer
        })

    return faqs


@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""

    if request.method == "POST":
        user_question = request.form.get(
            "question", ""
        ).lower().strip()

        faqs = load_faqs()

        best_match = None
        highest_score = 0

        for faq in faqs:
            keywords = faq["question"].lower().split()

            score = sum(
                1 for word in keywords
                if word in user_question
            )

            if score > highest_score:
                highest_score = score
                best_match = faq

        # Day 9: Answer only from the FAQ
        if best_match and highest_score > 0:
            answer = best_match["answer"]
        else:
            answer = "UNKNOWN"

    return render_template("index.html", answer=answer)


@app.route("/about")
def about():
    return "<h1>About</h1><p>Built by Kaviya.</p>"


if __name__ == "__main__":
    app.run(debug=True)
