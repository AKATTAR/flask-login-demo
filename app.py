from flask import Flask, request, render_template_string

app = Flask(__name__)

LOGIN_HTML = """
<h2>Login Demo</h2>
{% if error %}<p style="color:red;">{{ error }}</p>{% endif %}
<form method="post">
  <input name="username" placeholder="Username" required><br><br>
  <input name="password" type="password" placeholder="Password" required><br><br>
  <button type="submit">Login</button>
</form>
"""

WELCOME_HTML = """
<h2>Welcome HTML</h2>
{% if error %}<p style="color:red;">{{ error }}</p>{% endif %}
<form method="post">
  <input name="username" placeholder="Username" required><br><br>
  <input name="password" type="password" placeholder="Password" required><br><br>
  <button type="submit">Login</button>
  <button type="exit" formaction="/logout">Chal Nikal</button>
</form>
"""

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form.get("username") == "admin" and request.form.get("password") == "secret123":
            return render_template_string(WELCOME_HTML, error=None), 200
        return render_template_string(LOGIN_HTML, error="Invalid credentials"), 401
    return render_template_string(LOGIN_HTML, error=None), 200

@app.route("/logout", methods=["POST"])
def logout():
    #error handling
    if request.method == "POST":
        pass
    else:
        return render_template_string(LOGIN_HTML, error="Invalid request method"), 405
    return render_template_string(LOGIN_HTML, error=None), 200 

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
