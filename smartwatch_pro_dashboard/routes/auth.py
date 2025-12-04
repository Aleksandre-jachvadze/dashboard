from flask import Blueprint, render_template, request, redirect, session, flash
from models import add_user, verify_user

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/')
def root():
    return redirect('/login')

@auth_bp.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username','').strip()
        password = request.form.get('password','').strip()
        if not username or not password:
            flash("Provide username and password")
            return redirect('/register')
        try:
            add_user(username, password)
        except Exception as e:
            flash("Username already taken or error.")
            return redirect('/register')
        return redirect('/login')
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username','').strip()
        password = request.form.get('password','').strip()
        user = verify_user(username, password)
        if user:
            session['user_id'] = user[0]
            session['username'] = user[1]
            return redirect('/dashboard')
        flash("Invalid credentials")
        return redirect('/login')
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.pop('user_id', None)
    session.pop('username', None)
    return redirect('/login')
