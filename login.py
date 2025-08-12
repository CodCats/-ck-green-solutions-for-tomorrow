from flask import request, redirect, url_for, flash, render_template, session
from app import app, db, User

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']  # Note: This should be checked against a hashed password
        user = User.query.filter_by(username=username, password=password).first()
        if user:
            session['user_id'] = user.id
            flash('Login successful!', 'success')
            return redirect(url_for('forum'))
        else:
            flash('Login failed. Please try again.', 'danger')
    return render_template('login.html')