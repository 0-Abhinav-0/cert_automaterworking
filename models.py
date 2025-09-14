from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from supabase import create_client, Client
from config import Config

# Initialize Supabase client
supabase: Client = create_client(Config.SUPABASE_URL, Config.SUPABASE_KEY)

class User(UserMixin):
    """User model for Flask-Login"""
    
    def __init__(self, id, username, email, role):
        self.id = id
        self.username = username
        self.email = email
        self.role = role

class DatabaseManager:
    """Database operations manager"""
    
    @staticmethod
    def init_db():
        """Initialize Supabase tables if they don't exist"""
        try:
            # Check if tables exist by trying to query them
            supabase.table('users').select('id').limit(1).execute()
            supabase.table('clubs').select('id').limit(1).execute()
            supabase.table('events').select('id').limit(1).execute()
            supabase.table('certificates').select('id').limit(1).execute()
            print("✅ Supabase tables already exist")
        except Exception as e:
            print(f"⚠️  Tables may not exist. Please create them in Supabase: {e}")
            print("Required tables: users, clubs, events, certificates")
    
    @staticmethod
    def get_user_by_id(user_id):
        """Get user by ID"""
        try:
            response = supabase.table('users').select('id, username, email, role').eq('id', user_id).execute()
            if response.data:
                user_data = response.data[0]
                return User(user_data['id'], user_data['username'], user_data['email'], user_data['role'])
        except Exception as e:
            print(f"Error loading user: {e}")
        return None
    
    @staticmethod
    def get_user_by_username(username):
        """Get user by username"""
        try:
            response = supabase.table('users').select('*').eq('username', username).execute()
            if response.data:
                return response.data[0]
        except Exception as e:
            print(f"Error getting user by username: {e}")
        return None
    
    @staticmethod
    def create_user(username, email, password, role='user'):
        """Create a new user"""
        try:
            password_hash = generate_password_hash(password)
            response = supabase.table('users').insert({
                'username': username,
                'email': email,
                'password_hash': password_hash,
                'role': role
            }).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error creating user: {e}")
            return None
    
    @staticmethod
    def check_user_exists(username, email):
        """Check if user already exists"""
        try:
            response = supabase.table('users').select('id').or_(f'username.eq.{username},email.eq.{email}').execute()
            return len(response.data) > 0
        except Exception as e:
            print(f"Error checking user existence: {e}")
            return False
    
    @staticmethod
    def get_clubs():
        """Get all clubs"""
        try:
            response = supabase.table('clubs').select('*').order('created_at', desc=True).execute()
            return response.data
        except Exception as e:
            print(f"Error getting clubs: {e}")
            return []
    
    @staticmethod
    def create_club(name, description):
        """Create a new club"""
        try:
            response = supabase.table('clubs').insert({
                'name': name,
                'description': description
            }).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error creating club: {e}")
            return None
    
    @staticmethod
    def get_events():
        """Get all events with club names"""
        try:
            response = supabase.table('events').select('*, clubs(name)').order('date', desc=True).execute()
            events = response.data
            
            # Process events to flatten club names
            for event in events:
                if event.get('clubs'):
                    event['club_name'] = event['clubs']['name']
                else:
                    event['club_name'] = 'Unknown Club'
            
            return events
        except Exception as e:
            print(f"Error getting events: {e}")
            return []
    
    @staticmethod
    def create_event(name, date, club_id):
        """Create a new event"""
        try:
            response = supabase.table('events').insert({
                'name': name,
                'date': date,
                'club_id': club_id
            }).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error creating event: {e}")
            return None
    
    @staticmethod
    def get_event_by_id(event_id):
        """Get event by ID with club name"""
        try:
            response = supabase.table('events').select('*, clubs(name)').eq('id', event_id).execute()
            if response.data:
                event = response.data[0]
                if event.get('clubs'):
                    event['club_name'] = event['clubs']['name']
                else:
                    event['club_name'] = 'Unknown Club'
                return event
        except Exception as e:
            print(f"Error getting event: {e}")
        return None
    
    @staticmethod
    def update_event_template(event_id, template_path):
        """Update event with template path"""
        try:
            supabase.table('events').update({
                'template_path': template_path
            }).eq('id', event_id).execute()
            return True
        except Exception as e:
            print(f"Error updating event template: {e}")
            return False
    
    @staticmethod
    def update_event_csv(event_id, csv_path):
        """Update event with CSV path"""
        try:
            supabase.table('events').update({
                'csv_path': csv_path
            }).eq('id', event_id).execute()
            return True
        except Exception as e:
            print(f"Error updating event CSV: {e}")
            return False
    
    @staticmethod
    def get_certificates_by_event(event_id):
        """Get certificates for a specific event"""
        try:
            response = supabase.table('certificates').select('*').eq('event_id', event_id).execute()
            return response.data
        except Exception as e:
            print(f"Error getting certificates: {e}")
            return []
    
    @staticmethod
    def create_certificate(event_id, participant_name, participant_email, certificate_path):
        """Create a new certificate record"""
        try:
            response = supabase.table('certificates').insert({
                'event_id': event_id,
                'participant_name': participant_name,
                'participant_email': participant_email,
                'certificate_path': certificate_path
            }).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error creating certificate: {e}")
            return None
    
    @staticmethod
    def get_all_certificates():
        """Get all certificates with event names"""
        try:
            response = supabase.table('certificates').select('*, events(name)').order('generated_at', desc=True).execute()
            certificates = response.data
            
            # Process certificates to flatten event names
            for cert in certificates:
                if cert.get('events'):
                    cert['event_name'] = cert['events']['name']
                else:
                    cert['event_name'] = 'Unknown Event'
            
            return certificates
        except Exception as e:
            print(f"Error getting all certificates: {e}")
            return []
    
    @staticmethod
    def get_certificate_by_id(certificate_id):
        """Get certificate by ID"""
        try:
            response = supabase.table('certificates').select('*').eq('id', certificate_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            print(f"Error getting certificate: {e}")
            return None

