from flask import Flask, render_template, request, redirect, url_for, session
from helper import MemoryStorage

app = Flask(__name__)
app.secret_key = "cyber-security-student-key"
todo_manager = MemoryStorage()

@app.route('/')
def home():
    if 'email' not in session:
        session['email'] = 'guest'
        todo_manager.add_user('guest')
    
    user_email = session['email']
    active = todo_manager.get_user_tasks(user_email, completed=False)
    done = todo_manager.get_user_tasks(user_email, completed=True)
    return render_template('home.html', email=user_email, active=active, completed=done)

@app.route('/login_page')
def login_page():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password') 
    if email:
        session['email'] = email
        todo_manager.add_user(email)
    return redirect(url_for('home'))

@app.route('/forgot-password')
def forgot_password():
    return render_template('forgot_password.html')

@app.route('/logout')
def logout():
    session['email'] = 'guest'
    return redirect(url_for('home'))

@app.route('/add', methods=['POST'])
def add():
    content = request.form.get('task')
    is_urgent = request.form.get('urgent') == 'on'
    todo_manager.add_task(session['email'], content, is_urgent)
    return redirect(url_for('home'))

@app.route('/toggle/<string:l_type>/<int:t_id>')
def toggle(l_type, t_id):
    todo_manager.toggle_task(session['email'], t_id, l_type)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)