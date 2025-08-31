
from flask import Flask
from routes.auth import auth_bp
from routes.tasks import tasks_bp

app = Flask(__name__)
app.secret_key = 'your_secret_key'

app.register_blueprint(auth_bp)
app.register_blueprint(tasks_bp)

if __name__ == '__main__':
    app.run(debug=True)
