from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Simulated feedback storage
feedback_storage = []

@app.route("/feedback-form")
def feedback_form():
    return render_template("feedback_form.html")

@app.route("/submit-feedback", methods=["POST"])
def submit_feedback():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")

    feedback = {"name": name, "email": email, "message": message}
    feedback_storage.append(feedback)

    return redirect(url_for('thank_you'))

@app.route("/thank-you")
def thank_you():
    return render_template("thank_you.html")

@app.route("/feedbacks")
def feedbacks():
    user = request.args.get("user")
    if user:
        filtered = [f for f in feedback_storage if f["name"].lower() == user.lower()]
    else:
        filtered = feedback_storage
    return render_template("feedbacks.html", feedbacks=filtered, user=user)

@app.route("/user/<username>")
def user_feedback(username):
    user_data = [f for f in feedback_storage if f["name"].lower() == username.lower()]
    return render_template("user.html", username=username, feedbacks=user_data)

if __name__ == "__main__":
    app.run(debug=False)
