import json
import os
from models.task import Task

class TaskService:
    TASKS_FILE = 'data/tasks.json'

    def load_tasks(self):
        # Ensure file exists and is initialized
        os.makedirs(os.path.dirname(self.TASKS_FILE), exist_ok=True)
        if not os.path.exists(self.TASKS_FILE) or os.path.getsize(self.TASKS_FILE) == 0:
            with open(self.TASKS_FILE, 'w') as f:
                f.write('{}')
        # Load safely, tolerate malformed/empty JSON
        try:
            with open(self.TASKS_FILE, 'r') as f:
                data = json.load(f) or {}
        except Exception:
            data = {}
        return {u: [Task.from_dict(t) for t in tasks] for u, tasks in data.items()}

    def save_tasks(self, tasks):
        os.makedirs(os.path.dirname(self.TASKS_FILE), exist_ok=True)
        with open(self.TASKS_FILE, 'w') as f:
            json.dump({u: [t.to_dict() for t in ts] for u, ts in tasks.items()}, f, indent=2)

    def add_task(self, username, description):
        tasks = self.load_tasks()
        user_tasks = tasks.get(username, [])
        task_id = len(user_tasks) + 1
        new_task = Task(task_id, description)
        user_tasks.append(new_task)
        tasks[username] = user_tasks
        self.save_tasks(tasks)
        return new_task

    def get_tasks(self, username):
        tasks = self.load_tasks()
        return tasks.get(username, [])

    def complete_task(self, username, task_id):
        tasks = self.load_tasks()
        user_tasks = tasks.get(username, [])
        for task in user_tasks:
            if task.task_id == task_id:
                task.status = 'Completed'
        tasks[username] = user_tasks
        self.save_tasks(tasks)

    def delete_task(self, username, task_id):
        tasks = self.load_tasks()
        user_tasks = tasks.get(username, [])
        user_tasks = [task for task in user_tasks if task.task_id != task_id]
        tasks[username] = user_tasks
        self.save_tasks(tasks)
