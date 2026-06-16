from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        user_name = request.form.get("name")
        daily_goal = int(request.form.get("goal"))
        glasses_drunk = int(request.form.get("drunk"))
        left_to_drink = daily_goal - glasses_drunk
        result = {
            "name": user_name,
            "goal": daily_goal,
            "drunk": glasses_drunk,
            "left": left_to_drink
        }
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)