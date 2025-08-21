import secrets
from flask import Flask, request, make_response, redirect, url_for

app = Flask(__name__)

# ===== CONFIG =====
ADMIN_PASSWORD = "admin123"
COMMENT_LIST = []  # in-memory storage for comments
SESSIONS = {}      # active admin sessions

# ===== Public comment page =====
@app.route("/", methods=["GET", "POST"])
def comment_form():
    if request.method == "POST":
        comment = request.form.get("comment", "")
        # store comment in-memory
        COMMENT_LIST.append(comment)

    return f"""
    <h2>Leave a comment</h2>
    <form method="POST">
      <textarea name="comment" placeholder="Write your comment here"></textarea><br>
      <button type="submit">Submit</button>
    </form>
    <br>
    <a href="/admin/login">
      <button style="padding:10px 20px; font-size:16px;">Admin Login</button>
    </a>
  <a href="/admin">
      <button style="padding:5px 10px; font-size:16px;">Admin Panel</button> 
    </a>
    """

# ===== Admin login =====
@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        pw = request.form.get("password", "")
        if pw == ADMIN_PASSWORD:
            session_id = secrets.token_hex(16)
            SESSIONS[session_id] = True
            resp = make_response(redirect(url_for("admin_panel")))
            # Set cookie with 1-hour expiration
            resp.set_cookie("AdminSession", session_id, max_age=3600)
            return resp
        return "Incorrect password", 403

    return """
    <h2>Admin Login</h2>
    <form method="POST">
      Password: <input type="password" name="password"/>
      <button type="submit">Login</button>
    </form>
    """

# ===== Admin panel (protected) =====
@app.route("/admin")
def admin_panel():
    session_id = request.cookies.get("AdminSession")
    if not session_id or session_id not in SESSIONS:
        return redirect(url_for("admin_login"))

    # Render all comments unsafely
    comments_html = "<hr>".join(COMMENT_LIST)
    return f"""
    <h2>Admin Panel</h2>
    <p>Comments submitted by users:</p>
    <div style="border:1px solid #ccc; padding:10px;">{comments_html}</div>
  <a href="/">
      <button style="padding:5px 10px; font-size:16px;">Home</button>
    </a>
    """
if __name__ == "__main__":
    # Bind to all interfaces so you can test on your server (or localhost)
    # Change the port as needed (8081 for dummy_app, 5000 for notifier)
    app.run(host="0.0.0.0", port=8081, debug=True)