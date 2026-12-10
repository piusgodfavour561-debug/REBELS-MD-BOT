
import os
from flask import Flask, request, redirect, session, render_template_string

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-before-deployment")

ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD")

PAGE = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>REBELS CLAN MDBOT</title>
<style>
body {
  background:#080d13;color:white;
  font-family:Arial;margin:0;padding:20px;
}
.container {max-width:650px;margin:35px auto;}
header {padding:20px;background:#111d29;border-radius:15px;}
h1 {color:#21d68b;}
.card {
  background:#142231;padding:20px;
  margin-top:15px;border-radius:12px;
}
.status {color:#21d68b;font-weight:bold;}
a {color:#21d68b;text-decoration:none;}
button {
  background:#21d68b;color:#07130d;
  border:0;padding:12px 20px;
  border-radius:8px;font-weight:bold;
}
</style>
</head>
<body>
<div class="container">
<header>
<h1>メ REBELS CLAN</h1>
<p>MDBOT CONTROL PANEL</p>
<p class="status">● ADMIN DASHBOARD ACTIVE</p>
</header>
<div class="card">
<h3>Bot Overview</h3>
<p>WhatsApp: Not connected</p>
<p>Backend: Running</p>
</div>
<div class="card">
<h3>Bot Management</h3>
<p>WhatsApp connection</p>
<p>Bot commands</p>
<p>Authorized users</p>
<p>System settings</p>
</div>
<div class="card">
<a href="/logout"><button>LOG OUT</button></a>
</div>
</div>
</body>
</html>
"""

LOGIN = """
<h2>REBELS CLAN MDBOT</h2>
<form method="POST">
<input name="username" placeholder="Username" required>
<input name="password" type="password" placeholder="Password" required>
<button>Login</button>
</form>
{% if error %}<p>{{error}}</p>{% endif %}
"""

@app.route("/", methods=["GET"])
def home():
    if not session.get("admin"):
        return redirect("/login")
    return render_template_string(PAGE)

@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        if (ADMIN_USERNAME and ADMIN_PASSWORD
            and request.form.get("username") == ADMIN_USERNAME
            and request.form.get("password") == ADMIN_PASSWORD):
            session["admin"] = True
            return redirect("/")
        error = "Invalid login details"
    return render_template_string(LOGIN, error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@app.route("/health")
def health():
    return {"status": "running"}

if __name__ == "__main__":
    app.run(host="0.0.0.0",
            port=int(os.environ.get("PORT", 10000)))
