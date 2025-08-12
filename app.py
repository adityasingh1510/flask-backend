
from flask import Flask, request, jsonify, render_template_string, redirect, url_for,session
from flask import flash, get_flashed_messages

app = Flask(__name__)
app.secret_key = "some_secret_key"
users={"username":"","password":""}


page_html='''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Elegant Page</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        /* Reset */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: "Segoe UI", sans-serif;
            background: linear-gradient(135deg, #f0f4f8, #d9e2ec);
            color: #333;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 100vh;
        }

        .container {
            background-color: white;
            padding: 40px;
            border-radius: 12px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
            max-width: 400px;
            width: 90%;
            text-align: center;
        }

        h1 {
            margin-bottom: 20px;
            font-size: 2rem;
            color: #2a4365;
        }

        p {
            font-size: 1rem;
            color: #4a5568;
            margin-bottom: 30px;
        }

        .btn {
            padding: 12px 25px;
            background-color: #2b6cb0;
            color: white;
            border: none;
            border-radius: 8px;
            text-decoration: none;
            font-size: 1rem;
            transition: background-color 0.3s ease;
        }

        .btn:hover {
            background-color: #2c5282;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Welcome to Flask Auth Demo</h1>
        <p>A minimal and elegant example for your backend projects</p>
        <a href="/login" class="btn">Login</a>
        <a href="/signup" class="btn" style="margin-left: 10px;">Signup</a>
    </div>
</body>
</html>
'''
login_html='''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Login | Flask Auth</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        /* Reset */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #e2e8f0, #cbd5e0);
            display: flex;
            align-items: center;
            justify-content: center;
            height: 100vh;
        }

        .login-container {
            background: white;
            padding: 40px 30px;
            border-radius: 12px;
            box-shadow: 0 15px 30px rgba(0, 0, 0, 0.1);
            width: 90%;
            max-width: 400px;
        }

        .login-container h2 {
            text-align: center;
            color: #2a4365;
            margin-bottom: 25px;
        }

        .login-container form {
            display: flex;
            flex-direction: column;
        }

        .login-container input {
            padding: 12px;
            margin-bottom: 15px;
            border: 1px solid #cbd5e0;
            border-radius: 8px;
            font-size: 1rem;
        }

        .login-container button {
            background-color: #2b6cb0;
            color: white;
            padding: 12px;
            border: none;
            border-radius: 8px;
            font-size: 1rem;
            cursor: pointer;
            transition: background-color 0.3s ease;
        }

        .login-container button:hover {
            background-color: #2c5282;
        }

        .login-container .links {
            margin-top: 10px;
            text-align: center;
            font-size: 0.9rem;
        }

        .login-container .links a {
            color: #2b6cb0;
            text-decoration: none;
        }

        .login-container .error {
            color: red;
            text-align: center;
            margin-bottom: 15px;
        }
    </style>
</head>
<body>
    <div class="login-container">
        <h2>Login</h2>

        {% if message %}
            <div class="error">{{ message }}</div>
        {% endif %}

        <form method="POST" action="/login">
            <input type="text" name="username" placeholder="Username" required />
            <input type="password" name="password" placeholder="Password" required />
            <button type="submit">Login</button>
        </form>

        <div class="links">
            Don't have an account? <a href="/signup">Sign up here</a>
        </div>
    </div>
</body>
</html>
'''
signup_html='''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Signup | Flask Auth</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        /* Reset */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #e2e8f0, #cbd5e0);
            display: flex;
            align-items: center;
            justify-content: center;
            height: 100vh;
        }

        .signup-container {
            background: white;
            padding: 40px 30px;
            border-radius: 12px;
            box-shadow: 0 15px 30px rgba(0, 0, 0, 0.1);
            width: 90%;
            max-width: 400px;
        }

        .signup-container h2 {
            text-align: center;
            color: #2a4365;
            margin-bottom: 25px;
        }

        .signup-container form {
            display: flex;
            flex-direction: column;
        }

        .signup-container input {
            padding: 12px;
            margin-bottom: 15px;
            border: 1px solid #cbd5e0;
            border-radius: 8px;
            font-size: 1rem;
        }

        .signup-container button {
            background-color: #2b6cb0;
            color: white;
            padding: 12px;
            border: none;
            border-radius: 8px;
            font-size: 1rem;
            cursor: pointer;
            transition: background-color 0.3s ease;
        }

        .signup-container button:hover {
            background-color: #2c5282;
        }

        .signup-container .links {
            margin-top: 10px;
            text-align: center;
            font-size: 0.9rem;
        }

        .signup-container .links a {
            color: #2b6cb0;
            text-decoration: none;
        }

        .signup-container .error {
            color: red;
            text-align: center;
            margin-bottom: 15px;
        }
    </style>
</head>
<body>
    <div class="signup-container">
        <h2>Create Account</h2>

        {% if message %}
            <div class="error">{{ message }}</div>
        {% endif %}

        <form method="POST" action="/signup">
            <input type="text" name="username" placeholder="Username" required />
            <input type="password" name="password" placeholder="Password" required />
            <button type="submit">Signup</button>
        </form>

        <div class="links">
            Already have an account? <a href="/login">Login here</a>
        </div>
    </div>
</body>
</html>
'''
dashboard_html='''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>User Dashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body {
            margin: 0;
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #f0f4f8, #d9e2ec);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }

        .dashboard {
            background-color: #ffffff;
            padding: 40px 30px;
            border-radius: 12px;
            box-shadow: 0 15px 30px rgba(0, 0, 0, 0.1);
            width: 90%;
            max-width: 500px;
            text-align: center;
        }

        .dashboard h2 {
            color: #2a4365;
            margin-bottom: 20px;
        }

        .dashboard p {
            color: #4a5568;
            font-size: 1rem;
            margin-bottom: 30px;
        }

        .dashboard .btn {
            display: inline-block;
            padding: 12px 24px;
            background-color: #2b6cb0;
            color: #fff;
            text-decoration: none;
            border-radius: 8px;
            font-size: 1rem;
            transition: background-color 0.3s ease;
        }

        .dashboard .btn:hover {
            background-color: #2c5282;
        }
    </style>
</head>
<body>
    <div class="dashboard">
        <h2>Welcome, {{ username }}!</h2>
        <p>You have successfully logged in to your dashboard.</p>
        <a href="/logout" class="btn">Logout</a>
    </div>
</body>
</html>
'''
@app.route('/page')
def page():

    return render_template_string(page_html)
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username in users and users[username] == password:
            session['username'] = username
            return redirect(url_for('dashboard'))
        else:
            return render_template_string(login_html, message="Invalid username or password.")
    return render_template_string(login_html)


@app.route('/signup',methods=['GET', 'POST'])
def signup():
    if request.method=='POST':
        username=request.form['username']
        password=request.form['password']
        users[username] = password
        return redirect(url_for('login'))
    return render_template_string(signup_html)

@app.route('/dashboard')
def dashboard():
    return render_template_string(dashboard_html)

@app.route("/edit_profile",methods=["GET","POST"])
def edit_profile():
    if "username" not in session:
        return redirect(url_for("login"))
    username=session["username"]
    user_data=users[username]
    if request.method=="POST":
        new_name=request.form["name"]
        new_email=request.form["email"]

        user_data["name"]=new_name
        user_data["email"]=new_email

        return f"<h2>Profile updated!</h2><p>Name: {new_name}, Email: {new_email}</p>"
    return render_template_string("""
    <h2>Edit Profile</h2>
    <form method="POST">
        Name: <input name="name" value="{{user.name}}"><br>
        Email: <input name="email" value="{{user.email}}"><br>
        <input type="submit" value="Save Changes">
    </form>
    """, user=user_data)
if __name__ == '__main__':
    app.run(debug=True)
