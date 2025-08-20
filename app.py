# app.py
from flask import Flask, render_template, request, redirect, url_for, flash
from hypothesis_test import hypothesis_test

app = Flask(__name__)
app.secret_key = "replace_with_a_secure_secret"  # change for production

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    form = {}
    if request.method == "POST":
        try:
            # get form inputs
            n = int(request.form.get("n", 0))
            s_x = float(request.form.get("s_x", 0))
            p_u = float(request.form.get("p_u", 0))
            std_value = float(request.form.get("std_value", 0))
            ap = float(request.form.get("ap", 0.05))
            tails = int(request.form.get("tails", 1))
            is_pop = request.form.get("is_pop", "true") == "true"

            form = {
                "n": n, "s_x": s_x, "p_u": p_u,
                "std_value": std_value, "ap": ap, "tails": tails, "is_pop": is_pop
            }

            # validation (basic)
            if n <= 0:
                raise ValueError("Sample size n must be > 0")
            if ap <= 0 or ap >= 1:
                raise ValueError("Alpha must be between 0 and 1")

            # run test
            result = hypothesis_test(n, s_x, p_u, std_value, ap, tails=tails, is_population_std=is_pop)

        except Exception as e:
            flash(f"Error: {e}", "danger")

    return render_template("index.html", result=result, form=form)

if __name__ == "__main__":
    app.run(debug=True)
