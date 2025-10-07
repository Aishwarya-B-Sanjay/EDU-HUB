from flask import Flask, render_template, request
import webbrowser
import threading

app = Flask(__name__)

# Sample course content
courses = {
    "math": {"title": "Basic Math", "lessons": ["Addition", "Subtraction"]},
    "science": {"title": "Basic Science", "lessons": ["Plants", "Animals"]}
}

questions = {
    "math": {"2+2=?": "4"},
    "science": {"Sun is a star?": "Yes"}
}

@app.route('/')
def home():
    return render_template("home.html", courses=courses)

@app.route('/course/<name>')
def course(name):
    return render_template("course.html", course=courses[name], name=name)

@app.route('/quiz/<name>', methods=["GET", "POST"])
def quiz(name):
    qset = questions.get(name, {})
    score = None
    if request.method == "POST":
        score = 0
        for q, ans in qset.items():
            if request.form.get(q) == ans:
                score += 1
    return render_template("quiz.html", name=name, questions=qset, score=score)

if __name__ == "__main__":
    # Open browser after small delay so the server has time to start
    url = "http://127.0.0.1:5000/"
    threading.Timer(3.0, lambda: webbrowser.open(url)).start()
    app.run(debug=True)