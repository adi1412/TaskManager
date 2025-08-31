import json
import os
from models.user import User
from utils.password_utils import hash_password, verify_password

class AuthService:
    USERS_FILE = 'data/users.json'

    def load_users(self):
        # Ensure file exists and is initialized
        os.makedirs(os.path.dirname(self.USERS_FILE), exist_ok=True)
        if not os.path.exists(self.USERS_FILE) or os.path.getsize(self.USERS_FILE) == 0:
            with open(self.USERS_FILE, 'w') as f:
                f.write('{}')
        # Load safely, tolerate malformed JSON
        try:
            with open(self.USERS_FILE, 'r') as f:
                data = json.load(f) or {}
        except Exception:
            data = {}
        return {u: User.from_dict(info) for u, info in data.items()}

    def save_users(self, users):
        os.makedirs(os.path.dirname(self.USERS_FILE), exist_ok=True)
        with open(self.USERS_FILE, 'w') as f:
            json.dump({u: user.to_dict() for u, user in users.items()}, f, indent=2)

    def register(self, username, password):
        users = self.load_users()
        if username in users:
            return False, "Username already exists"
        users[username] = User(username, hash_password(password))
        self.save_users(users)
        return True, "Registration successful"

    def login(self, username, password):
        users = self.load_users()
        user = users.get(username)
        if user and verify_password(user.password_hash, password):
            return True, "Login successful"
        return False, "Invalid credentials"
