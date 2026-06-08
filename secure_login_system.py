from flask import Flask, request, redirect, session, render_template_string
import sqlite3
import bcrypt

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Create database
conn = sqlite3.connect("users.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

conn.commit()
conn.close()

# Home Page
@app.route("/")
def home():
    if "user" in session:
        return f"""
        <h2>Welcome {session['user']}</h2>
        <a href='/logout'>Logout</a>
        """
    return """
    <h2>Secure Login System</h2>
    <a href='/register'>Register</a><br><br>
    <a href='/login'>Login</a>
    """

# Register
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if len(username) < 3 or len(password) < 6:
            return "Username or password too short!"

        hashed = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        )

        try:
            conn = sqlite3.connect("users.db")
            c = conn.cursor()

            c.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, hashed)
            )

            conn.commit()
            conn.close()

            return redirect("/login")

        except:
            return "Username already exists!"

    return render_template_string("""
    <h2>Register</h2>
    <form method="POST">
        Username:<br>
        <input type="text" name="username"><br><br>
        Password:<br>
        <input type="password" name="password"><br><br>
        <button type="submit">Register</button>
    </form>
    """)

# Login
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        c = conn.cursor()

        c.execute(
            "SELECT password FROM users WHERE username=?",
            (username,)
        )

        user = c.fetchone()
        conn.close()

        if user and bcrypt.checkpw(
            password.encode(),
            user[0]
        ):
            session["user"] = username
            return redirect("/")

        return "Invalid credentials!"

    return render_template_string("""
    <h2>Login</h2>
    <form method="POST">
        Username:<br>
        <input type="text" name="username"><br><br>
        Password:<br>
        <input type="password" name="password"><br><br>
        <button type="submit">Login</button>
    </form>
    """)

# Logout
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)