from flask import render_template, request, redirect, url_for, flash, send_file
from flask_login import login_user, login_required, logout_user, current_user
from werkzeug.security import check_password_hash
import os
from config import Config
from models import DatabaseManager, User
from utils import (
    allowed_template_file, allowed_csv_file, generate_certificate, 
    process_csv_file, save_template_file, save_csv_file, get_certificate_path
)

def init_routes(app):
    """Initialize all routes for the Flask app"""
    
    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
            username = request.form['username']
            email = request.form['email']
            password = request.form['password']
            confirm_password = request.form['confirm_password']
            
            if password != confirm_password:
                flash('Passwords do not match!', 'error')
                return render_template('register.html')
            
            # Check if user already exists
            if DatabaseManager.check_user_exists(username, email):
                flash('Username or email already exists!', 'error')
                return render_template('register.html')
            
            # Create new user
            user = DatabaseManager.create_user(username, email, password)
            if user:
                flash('Registration successful! Please login.', 'success')
                return redirect(url_for('login'))
            else:
                flash('Registration failed!', 'error')
                return render_template('register.html')
        
        return render_template('register.html')

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            username = request.form['username']
            password = request.form['password']
            
            user_data = DatabaseManager.get_user_by_username(username)
            if user_data and check_password_hash(user_data['password_hash'], password):
                user = User(user_data['id'], user_data['username'], user_data['email'], user_data['role'])
                login_user(user)
                flash('Login successful!', 'success')
                return redirect(url_for('dashboard'))
            
            flash('Invalid username or password!', 'error')
        
        return render_template('login.html')

    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        flash('You have been logged out.', 'info')
        return redirect(url_for('index'))

    @app.route('/dashboard')
    @login_required
    def dashboard():
        try:
            clubs = DatabaseManager.get_clubs()
            events = DatabaseManager.get_events()
            return render_template('dashboard.html', clubs=clubs, events=events)
        except Exception as e:
            flash(f'Error loading dashboard: {str(e)}', 'error')
            return render_template('dashboard.html', clubs=[], events=[])

    @app.route('/clubs')
    @login_required
    def clubs():
        try:
            clubs = DatabaseManager.get_clubs()
            return render_template('clubs.html', clubs=clubs)
        except Exception as e:
            flash(f'Error loading clubs: {str(e)}', 'error')
            return render_template('clubs.html', clubs=[])

    @app.route('/clubs/new', methods=['GET', 'POST'])
    @login_required
    def new_club():
        if current_user.role != 'admin':
            flash('Access denied. Admin privileges required.', 'error')
            return redirect(url_for('clubs'))
        
        if request.method == 'POST':
            name = request.form['name']
            description = request.form['description']
            
            club = DatabaseManager.create_club(name, description)
            if club:
                flash('Club created successfully!', 'success')
                return redirect(url_for('clubs'))
            else:
                flash('Error creating club!', 'error')
        
        return render_template('new_club.html')

    @app.route('/events')
    @login_required
    def events():
        try:
            events = DatabaseManager.get_events()
            return render_template('events.html', events=events)
        except Exception as e:
            flash(f'Error loading events: {str(e)}', 'error')
            return render_template('events.html', events=[])

    @app.route('/events/new', methods=['GET', 'POST'])
    @login_required
    def new_event():
        if current_user.role != 'admin':
            flash('Access denied. Admin privileges required.', 'error')
            return redirect(url_for('events'))
        
        if request.method == 'POST':
            name = request.form['name']
            date = request.form['date']
            club_id = request.form['club_id']
            
            event = DatabaseManager.create_event(name, date, club_id)
            if event:
                flash('Event created successfully!', 'success')
                return redirect(url_for('events'))
            else:
                flash('Error creating event!', 'error')
        
        # Get clubs for dropdown
        try:
            clubs = DatabaseManager.get_clubs()
        except Exception as e:
            clubs = []
            flash(f'Error loading clubs: {str(e)}', 'error')
        
        return render_template('new_event.html', clubs=clubs)

    @app.route('/events/<int:event_id>')
    @login_required
    def event_detail(event_id):
        try:
            event = DatabaseManager.get_event_by_id(event_id)
            if not event:
                flash('Event not found!', 'error')
                return redirect(url_for('events'))
            
            certificates = DatabaseManager.get_certificates_by_event(event_id)
            return render_template('event_detail.html', event=event, certificates=certificates, fonts=Config.AVAILABLE_FONTS)
        except Exception as e:
            flash(f'Error loading event: {str(e)}', 'error')
            return redirect(url_for('events'))

    @app.route('/events/<int:event_id>/upload_template', methods=['POST'])
    @login_required
    def upload_template(event_id):
        if current_user.role != 'admin':
            flash('Access denied. Admin privileges required.', 'error')
            return redirect(url_for('event_detail', event_id=event_id))
        
        if 'template' not in request.files:
            flash('No file selected!', 'error')
            return redirect(url_for('event_detail', event_id=event_id))
        
        file = request.files['template']
        if file.filename == '':
            flash('No file selected!', 'error')
            return redirect(url_for('event_detail', event_id=event_id))
        
        if not allowed_template_file(file.filename):
            flash('Invalid file type! Please upload PNG, JPG, or PDF files.', 'error')
            return redirect(url_for('event_detail', event_id=event_id))
        
        template_path = save_template_file(file, event_id)
        if template_path and DatabaseManager.update_event_template(event_id, template_path):
            flash('Template uploaded successfully!', 'success')
        else:
            flash('Error uploading template!', 'error')
        
        return redirect(url_for('event_detail', event_id=event_id))

    @app.route('/events/<int:event_id>/upload_csv', methods=['POST'])
    @login_required
    def upload_csv(event_id):
        if current_user.role != 'admin':
            flash('Access denied. Admin privileges required.', 'error')
            return redirect(url_for('event_detail', event_id=event_id))
        
        if 'csv_file' not in request.files:
            flash('No file selected!', 'error')
            return redirect(url_for('event_detail', event_id=event_id))
        
        file = request.files['csv_file']
        if file.filename == '':
            flash('No file selected!', 'error')
            return redirect(url_for('event_detail', event_id=event_id))
        
        if not allowed_csv_file(file.filename):
            flash('Invalid file type! Please upload CSV files.', 'error')
            return redirect(url_for('event_detail', event_id=event_id))
        
        csv_path = save_csv_file(file, event_id)
        if csv_path and DatabaseManager.update_event_csv(event_id, csv_path):
            flash('CSV file uploaded successfully!', 'success')
        else:
            flash('Error uploading CSV!', 'error')
        
        return redirect(url_for('event_detail', event_id=event_id))

    @app.route('/events/<int:event_id>/generate_certificates', methods=['POST'])
    @login_required
    def generate_certificates(event_id):
        if current_user.role != 'admin':
            flash('Access denied. Admin privileges required.', 'error')
            return redirect(url_for('event_detail', event_id=event_id))
        
        try:
            event = DatabaseManager.get_event_by_id(event_id)
            if not event:
                flash('Event not found!', 'error')
                return redirect(url_for('events'))
            
            if not event.get('template_path') or not event.get('csv_path'):
                flash('Both template and CSV files are required!', 'error')
                return redirect(url_for('event_detail', event_id=event_id))
            
            # Get form data
            selected_font = request.form.get('font', 'arial')
            font_size = int(request.form.get('font_size', 60))
            text_x = int(request.form.get('text_x', Config.DEFAULT_TEXT_X))
            text_y = int(request.form.get('text_y', Config.DEFAULT_TEXT_Y))
            
            # Process CSV file
            participants = process_csv_file(event['csv_path'])
            
            if not participants:
                flash('No participants found in CSV file!', 'error')
                return redirect(url_for('event_detail', event_id=event_id))
            
            # Generate certificates for each participant
            generated_count = 0
            for participant in participants:
                cert_path = get_certificate_path(event_id, participant['name'])
                
                # Generate certificate with only participant name
                if generate_certificate(event['template_path'], participant['name'], cert_path, selected_font, font_size, text_x, text_y):
                    # Save certificate record to database
                    DatabaseManager.create_certificate(event_id, participant['name'], participant['email'], cert_path)
                    generated_count += 1
            
            flash(f'{generated_count} certificates generated successfully!', 'success')
            
        except Exception as e:
            flash(f'Error generating certificates: {str(e)}', 'error')
        
        return redirect(url_for('event_detail', event_id=event_id))

    @app.route('/certificates/<int:certificate_id>/download')
    @login_required
    def download_certificate(certificate_id):
        try:
            certificate = DatabaseManager.get_certificate_by_id(certificate_id)
            if not certificate:
                flash('Certificate not found!', 'error')
                return redirect(url_for('events'))
            
            cert_path = certificate['certificate_path']
            
            if not os.path.exists(cert_path):
                flash('Certificate file not found!', 'error')
                return redirect(url_for('events'))
            
            # Send the file
            return send_file(cert_path, as_attachment=True, download_name=f"certificate_{certificate['participant_name']}.pdf")
            
        except Exception as e:
            flash(f'Error downloading certificate: {str(e)}', 'error')
            return redirect(url_for('events'))

    @app.route('/certificates')
    @login_required
    def certificates():
        try:
            certificates = DatabaseManager.get_all_certificates()
            return render_template('certificates.html', certificates=certificates)
        except Exception as e:
            flash(f'Error loading certificates: {str(e)}', 'error')
            return render_template('certificates.html', certificates=[])
