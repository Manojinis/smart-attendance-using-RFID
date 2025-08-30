# app.py
from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # use a strong random key!

ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'admin123'
RESET_KEY = '12345'  # You can make this more secure
ADMIN_CREDENTIALS = {'username': 'admin', 'password': 'admin123'}  # You can replace this with DB or file
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == ADMIN_CREDENTIALS['username'] and password == ADMIN_CREDENTIALS['password']:
            session['admin'] = True
            return redirect('/admin/dashboard')

        else:
            return render_template('login.html', error='Invalid credentials')
    return render_template('login.html')

@app.route('/users')
def user_list():
    conn = sqlite3.connect('attendance.db')
    conn.row_factory = sqlite3.Row  # allows dictionary-like access
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()
    return render_template("user_list.html", users=users)

@app.route('/delete/<int:user_id>')
def delete_user(user_id):
    conn = sqlite3.connect('attendance.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()
    return "<script>alert('Deleted Successfully!'); window.location.href='/users';</script>"

# 🧾 Logout
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')
# Add reset password logic
@app.route('/forgot', methods=['GET', 'POST'])
def forgot():
    if request.method == 'POST':
        key = request.form['reset_key']
        if key == RESET_KEY:
            return render_template('reset.html')
        else:
            return render_template('forgot.html', error='Invalid reset key')
    return render_template('forgot.html')

@app.route('/reset', methods=['POST'])
def reset():
    new_password = request.form['new_password']
    ADMIN_CREDENTIALS['password'] = new_password
    return redirect('/login')


# 🔐 Admin dashboard
@app.route('/admin/dashboard')
def admin_dashboard():
    conn = sqlite3.connect('attendance.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()
    return render_template("dashboard.html", users=users)

# ⛔ Prevent accessing `/` directly
@app.route('/')
def index():
    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=True)
