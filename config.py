import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration class"""
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')
    UPLOAD_FOLDER = 'uploads'
    CERTIFICATES_FOLDER = 'certificates'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # File Extensions
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'pdf'}
    ALLOWED_CSV_EXTENSIONS = {'csv'}
    
    # Available fonts for certificate generation
    AVAILABLE_FONTS = {
        'arial': 'Arial',
        'times': 'Times New Roman',
        'helvetica': 'Helvetica',
        'courier': 'Courier New',
        'georgia': 'Georgia',
        'verdana': 'Verdana'
    }
    
    # Default text positioning (x, y coordinates)
    DEFAULT_TEXT_X = 400  # Default X position (width)
    DEFAULT_TEXT_Y = 300  # Default Y position (height)
    
    # Supabase Configuration
    SUPABASE_URL = os.getenv('SUPABASE_URL')
    SUPABASE_KEY = os.getenv('SUPABASE_ANON_KEY')
    
    @classmethod
    def validate_config(cls):
        """Validate that required configuration is present"""
        if not cls.SUPABASE_URL or not cls.SUPABASE_KEY:
            raise ValueError("SUPABASE_URL and SUPABASE_ANON_KEY must be set in environment variables")
    
    @classmethod
    def create_directories(cls):
        """Create necessary directories"""
        os.makedirs(cls.UPLOAD_FOLDER, exist_ok=True)
        os.makedirs(cls.CERTIFICATES_FOLDER, exist_ok=True)
        os.makedirs(os.path.join(cls.UPLOAD_FOLDER, 'templates'), exist_ok=True)
        os.makedirs(os.path.join(cls.UPLOAD_FOLDER, 'csv'), exist_ok=True)

