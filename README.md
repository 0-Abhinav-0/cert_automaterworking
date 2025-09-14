# 🏆 Certificate Manager

A comprehensive web application that streamlines certificate generation and distribution for clubs and events. From user registration to automated certificate creation, this system handles the entire workflow with elegance and efficiency.

## 🌟 Features

### 🔐 Authentication Foundation
- **Secure User Registration** with password hashing
- **Login/Logout** with session management
- **Role-based Access Control** (Admin/User permissions)
- **Session Security** with proper validation

### 🏢 Club & Event Management
- **Clubs Dashboard** - Browse all available clubs
- **Club Detail Pages** - View club events and information
- **Event Pages** - Detailed event information and management
- **Admin Forms** - Create and manage clubs/events

### 📁 File Upload System
- **Certificate Templates** (PNG, JPG, PDF formats)
- **CSV Participant Lists** (Name, Email, Additional Fields)
- **Secure File Handling** with validation and sanitization
- **Organized Storage** in dedicated directories

### 🎨 Certificate Generation Engine
- **Automated Processing** - Batch certificate creation
- **Template Overlay** - Precise name placement on certificates
- **PDF Output** - High-quality, printable certificates
- **Smart Storage** - Organized by event and participant

### 📨 Certificate Distribution
- **Download Links** - Direct certificate access
- **Email Integration** (Optional) - Automated delivery
- **Search & Filter** - Find specific certificates quickly
- **Distribution Dashboard** - Track delivery status

### ✨ UI/UX Excellence
- **Modern Bootstrap 5** styling
- **Responsive Design** for all devices
- **Intuitive Navigation** with breadcrumbs
- **Search Functionality** across all content
- **Clean Admin Interface** for management tasks

## 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Database**: SQLite (with Supabase support)
- **Frontend**: HTML5 + CSS3 + JavaScript + Bootstrap 5
- **Authentication**: Flask-Login + Session Management
- **File Processing**: ReportLab, Pillow, CSV handling
- **Security**: Werkzeug password hashing

## 📁 Project Structure

```
certificate-manager/
├── 🏗️  app.py              # Main Flask application
├── 📊  requirements.txt     # Python dependencies
├── 🎨  static/             # CSS, JS, images
├── 📄  templates/          # HTML templates
├── 📤  uploads/            # Certificate templates & CSV files
├── 🏅  certificates/       # Generated certificates
└── 💾  instance/           # SQLite database
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Supabase account and project

### Supabase Setup

1. **Create a Supabase Project**
   - Go to [supabase.com](https://supabase.com) and create an account
   - Create a new project
   - Note down your project URL and anon key

2. **Set up the Database**
   - Go to your Supabase project dashboard
   - Navigate to the SQL Editor
   - Copy and paste the contents of `supabase_setup.sql`
   - Run the script to create all necessary tables and policies

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd certificate-manager
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   - Copy `env_example.txt` to `.env`
   - Update the `.env` file with your Supabase credentials:
   ```env
   SUPABASE_URL=your_supabase_project_url
   SUPABASE_ANON_KEY=your_supabase_anon_key
   SECRET_KEY=your-secret-key-change-in-production
   ```

5. **Create an admin user**
   ```bash
   python create_admin.py
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

7. **Access the application**
   - Open your browser and go to `http://localhost:5000`
   - Login with admin credentials (admin/admin123) or register a new account

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
SECRET_KEY=your-secret-key-here
DATABASE_URL=your-database-url
UPLOAD_FOLDER=uploads
CERTIFICATES_FOLDER=certificates
```

### Database Setup

The application uses Supabase as the database backend. Make sure to:

1. Run the `supabase_setup.sql` script in your Supabase SQL Editor
2. Configure your environment variables with Supabase credentials
3. Test the connection by running the application

For production, consider:
- Setting up proper Row Level Security (RLS) policies
- Configuring backup strategies
- Monitoring database performance

## 📊 Database Schema

### Users Table
- `id` - Primary key
- `username` - Unique username
- `email` - Unique email address
- `password_hash` - Hashed password
- `role` - User role (user/admin)
- `created_at` - Account creation timestamp

### Clubs Table
- `id` - Primary key
- `name` - Club name
- `description` - Club description
- `created_at` - Club creation timestamp

### Events Table
- `id` - Primary key
- `name` - Event name
- `date` - Event date
- `club_id` - Foreign key to clubs
- `template_path` - Path to certificate template
- `csv_path` - Path to participant CSV
- `created_at` - Event creation timestamp

### Certificates Table
- `id` - Primary key
- `event_id` - Foreign key to events
- `participant_name` - Participant name
- `participant_email` - Participant email
- `certificate_path` - Path to generated certificate
- `generated_at` - Generation timestamp

## 🔐 Security Features

- **Password Hashing**: Uses Werkzeug's secure password hashing
- **Session Management**: Flask-Login for secure session handling
- **Role-based Access**: Admin and user role separation
- **File Validation**: Secure file upload with type checking
- **SQL Injection Protection**: Parameterized queries

## 🎨 UI Components

### Bootstrap 5 Integration
- Modern, responsive design
- Mobile-first approach
- Consistent styling across all pages
- Interactive components (modals, dropdowns, etc.)

### Custom Styling
- Gradient backgrounds
- Card-based layouts
- Hover effects and transitions
- Professional color scheme

## 📈 Development Roadmap

### Phase 1: ✅ Authentication Foundation
- [x] User registration and login
- [x] Session management
- [x] Role-based access control

### Phase 2: ✅ Club & Event Management
- [x] Club creation and management
- [x] Event creation and management
- [x] Dashboard with overview

### Phase 3: ✅ File Upload System
- [x] Certificate template upload (PNG, JPG, PDF)
- [x] CSV participant list upload
- [x] File validation and security
- [x] Organized file storage

### Phase 4: ✅ Certificate Generation Engine
- [x] Template processing with Pillow
- [x] Dynamic name placement algorithms
- [x] PDF generation with high quality
- [x] Batch processing for multiple participants

### Phase 5: ✅ Certificate Distribution
- [x] Download system with secure file serving
- [x] Certificate listing and management
- [x] Individual certificate downloads
- [x] Distribution tracking in database

### Phase 6: 🔄 UI/UX Excellence
- [ ] Advanced search
- [ ] Analytics dashboard
- [ ] Mobile optimization
- [ ] Performance improvements

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/your-repo/issues) page
2. Create a new issue with detailed information
3. Contact the development team

## 🙏 Acknowledgments

- Flask community for the excellent web framework
- Bootstrap team for the responsive UI framework
- ReportLab for PDF generation capabilities
- All contributors and users of this project

---

**Built with ❤️ for efficient certificate management**
