from flask import Blueprint, render_template, request, redirect, session, url_for
from services.task_service import TaskService

tasks_bp = Blueprint('tasks', __name__)
task_service = TaskService()

@tasks_bp.route('/tasks')
def tasks():
	if 'username' not in session:
		return redirect(url_for('auth.login'))
	user_tasks = task_service.get_tasks(session['username'])
	return render_template('tasks.html', tasks=user_tasks)

@tasks_bp.route('/add', methods=['GET', 'POST'])
def add_task():
	if 'username' not in session:
		return redirect(url_for('auth.login'))
	if request.method == 'POST':
		desc = request.form['description']
		task_service.add_task(session['username'], desc)
		return redirect(url_for('tasks.tasks'))
	return render_template('add_task.html')

@tasks_bp.route('/complete/<int:task_id>')
def complete_task(task_id):
	if 'username' not in session:
		return redirect(url_for('auth.login'))
	task_service.complete_task(session['username'], task_id)
	return redirect(url_for('tasks.tasks'))

@tasks_bp.route('/delete/<int:task_id>')
def delete_task(task_id):
	if 'username' not in session:
		return redirect(url_for('auth.login'))
	task_service.delete_task(session['username'], task_id)
	return redirect(url_for('tasks.tasks'))
