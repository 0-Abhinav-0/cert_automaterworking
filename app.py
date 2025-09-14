from flask import Flask
from flask_login import LoginManager
from config import Config
from models import DatabaseManager
from routes import init_routes

def create_app():
    """Application factory function"""
    
    # Validate configuration
    Config.validate_config()
    
    # Create Flask app
    app = Flask(__name__)
    
    # Configure app
    app.config['SECRET_KEY'] = Config.SECRET_KEY
    app.config['UPLOAD_FOLDER'] = Config.UPLOAD_FOLDER
    app.config['CERTIFICATES_FOLDER'] = Config.CERTIFICATES_FOLDER
    app.config['MAX_CONTENT_LENGTH'] = Config.MAX_CONTENT_LENGTH
    
    # Create necessary directories
    Config.create_directories()
    
    # Initialize Flask-Login
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'login'
    
    @login_manager.user_loader
    def load_user(user_id):
        return DatabaseManager.get_user_by_id(user_id)
    
    # Initialize routes
    init_routes(app)
    
    return app

if __name__ == '__main__':
    # Initialize database
    DatabaseManager.init_db()
    
    # Create and run app
    app = create_app()
    app.run(debug=True)
