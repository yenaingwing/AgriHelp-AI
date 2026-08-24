from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from app.models.user import User
from app import db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        user = User.query.filter_by(email=email).first()

        if not user or not check_password_hash(user.password_hash, password):
            flash('Invalid email or password. Please try again.', 'danger')
            return redirect(url_for('auth.login'))

        # Store user session securely
        session['user_id'] = user.id
        session['user_name'] = user.name
        session['user_role'] = user.role

        flash(f'Welcome back, {user.name}!', 'success')
        # FIX: Point to 'dashboard.index' instead of 'home'
        return redirect(url_for('dashboard.index'))

    return render_template('login.html')

@auth_bp.route('/signup', methods=['POST'])
def signup():
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip().lower()
    password = request.form.get('password', '')

    if not name or not email or not password:
        flash('All fields are required.', 'danger')
        return redirect(url_for('auth.login'))

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        flash('Email address already registered.', 'danger')
        return redirect(url_for('auth.login'))

    # Hash the password securely
    hashed_password = generate_password_hash(password, method='scrypt')

    new_user = User(
        name=name,
        email=email,
        password_hash=hashed_password
    )

    db.session.add(new_user)
    db.session.commit()

    flash('Registration successful! Please log in.', 'success')
    return redirect(url_for('auth.login'))

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect(url_for('auth.login'))