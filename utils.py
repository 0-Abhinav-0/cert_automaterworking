import os
import csv
from werkzeug.utils import secure_filename
from PIL import Image, ImageDraw, ImageFont
from config import Config

def allowed_file(filename, allowed_extensions):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in allowed_extensions

def allowed_template_file(filename):
    """Check if template file is allowed"""
    return allowed_file(filename, Config.ALLOWED_EXTENSIONS)

def allowed_csv_file(filename):
    """Check if CSV file is allowed"""
    return allowed_file(filename, Config.ALLOWED_CSV_EXTENSIONS)

def generate_certificate(template_path, participant_name, output_path, selected_font='arial', font_size=60, text_x=None, text_y=None):
    """Generate a certificate by overlaying participant name on a template image"""
    try:
        # Use default positions if not provided
        if text_x is None:
            text_x = Config.DEFAULT_TEXT_X
        if text_y is None:
            text_y = Config.DEFAULT_TEXT_Y
        
        # Open the template image
        with Image.open(template_path) as img:
            # Convert to RGB if necessary
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Create a drawing object
            draw = ImageDraw.Draw(img)
            
            # Try to load the selected font
            try:
                # Map font names to system fonts
                font_mapping = {
                    'arial': 'arial.ttf',
                    'times': 'times.ttf',
                    'helvetica': 'arial.ttf',  # Fallback to arial
                    'courier': 'cour.ttf',
                    'georgia': 'georgia.ttf',
                    'verdana': 'verdana.ttf'
                }
                
                font_file = font_mapping.get(selected_font, 'arial.ttf')
                font = ImageFont.truetype(font_file, font_size)
            except:
                # Fallback to default font
                font = ImageFont.load_default()
            
            # Draw the participant name at the specified position
            draw.text((text_x, text_y), participant_name, fill='black', font=font)
            
            # Save the certificate
            img.save(output_path, 'PDF', resolution=100.0)
            
            return True
    except Exception as e:
        print(f"Error generating certificate: {e}")
        return False

def process_csv_file(csv_path):
    """Process CSV file and extract participant names"""
    participants = []
    try:
        with open(csv_path, 'r', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
                # Look for common name columns
                name = None
                for key in ['name', 'Name', 'NAME', 'full_name', 'Full Name', 'participant_name']:
                    if key in row and row[key].strip():
                        name = row[key].strip()
                        break
                
                if name:
                    participants.append({
                        'name': name,
                        'email': row.get('email', '').strip() if 'email' in row else '',
                        'row_data': row
                    })
    except Exception as e:
        print(f"Error processing CSV: {e}")
    
    return participants

def save_template_file(file, event_id):
    """Save uploaded template file"""
    try:
        filename = secure_filename(f"template_{event_id}_{file.filename}")
        template_path = os.path.join(Config.UPLOAD_FOLDER, 'templates', filename)
        file.save(template_path)
        return template_path
    except Exception as e:
        print(f"Error saving template file: {e}")
        return None

def save_csv_file(file, event_id):
    """Save uploaded CSV file"""
    try:
        filename = secure_filename(f"participants_{event_id}_{file.filename}")
        csv_path = os.path.join(Config.UPLOAD_FOLDER, 'csv', filename)
        file.save(csv_path)
        return csv_path
    except Exception as e:
        print(f"Error saving CSV file: {e}")
        return None

def generate_certificate_filename(event_id, participant_name):
    """Generate certificate filename"""
    safe_name = participant_name.replace(' ', '_').replace('/', '_').replace('\\', '_')
    return f"certificate_{event_id}_{safe_name}.pdf"

def get_certificate_path(event_id, participant_name):
    """Get full certificate path"""
    filename = generate_certificate_filename(event_id, participant_name)
    return os.path.join(Config.CERTIFICATES_FOLDER, filename)
