
from flask import Blueprint, render_template, request, redirect, session, url_for, flash, current_app
from services.auth_service import AuthService

auth_bp = Blueprint('auth', __name__)
auth_service = AuthService()

@auth_bp.route('/')
def home():
	return redirect(url_for('auth.login'))

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
	if request.method == 'POST':
		username = request.form['username']
		password = request.form['password']
		success, message = auth_service.register(username, password)
		flash(message, 'success' if success else 'error')
		if success:
			return redirect(url_for('auth.login'))
		# PRG: redirect back to register on failure to avoid resubmission on refresh
		return redirect(url_for('auth.register'))
	return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
	if request.method == 'POST':
		username = request.form['username']
		password = request.form['password']
		success, message = auth_service.login(username, password)
		flash(message, 'success' if success else 'error')
		if success:
			session['username'] = username
			return redirect(url_for('tasks.tasks'))
		# PRG: redirect back to login on failure to avoid resubmission on refresh
		return redirect(url_for('auth.login'))
	return render_template('login.html')

@auth_bp.route('/logout')
def logout():
	session.pop('username', None)
	session.pop('_flashes', None)
	return redirect(url_for('auth.login'))

# Dev utility: auto-login for screenshots/automation when debug is enabled
@auth_bp.route('/dev/autologin/<username>')
def dev_autologin(username):
	# Only allow in debug mode to avoid misuse
	if not current_app.debug:
		return redirect(url_for('auth.login'))
	session['username'] = username
	flash(f"Auto login as {username}", 'success')
	return redirect(url_for('tasks.tasks'))
