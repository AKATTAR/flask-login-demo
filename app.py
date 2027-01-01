cat << 'EOF' > app.py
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

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form.get("username") == "admin" and request.form.get("password") == "secret123":
            return "<h2>Welcome, admin!</h2>", 200
        return render_template_string(LOGIN_HTML, error="Invalid credentials"), 401
    return render_template_string(LOGIN_HTML, error=None), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
EOF
