from flask import Flask
from flask_login import LoginManager
from config import Config

from utils.database import db

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)

login_manager.login_view = "auth.login"

# Import model AFTER app/db setup
from models.user_model import User

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Import routes AFTER initialization
from routes.auth_routes import auth

app.register_blueprint(auth)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)