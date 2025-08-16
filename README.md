# EduManage - School Management System

A comprehensive Flask-based web application featuring dual interfaces for educational institutions. The system provides separate portals for administrators and students, with complete CRUD operations and rich educational content.

## Features

### 🏠 Home Portal
- Platform overview with feature highlights
- Easy navigation to admin or student portals
- Clean, modern interface

### 👨‍💼 Admin Portal (Green Theme)
- **Dashboard**: Statistical overview with entity counts and recent activities
- **Student Management**: Complete CRUD operations for student records
- **Teacher Management**: Manage teacher profiles and qualifications
- **Class Management**: Create and manage courses with schedules
- **Enrollment System**: Handle student-class enrollments
- **Grade Management**: Record and track student performance
- **Search Functionality**: Text-based search across all entities

### 🎓 Student Portal (Blue Theme)
- **Class Browser**: View available classes with detailed information
- **Subject Catalog**: Explore 8 subjects with rich educational content
- **Grade Tracking**: Personal academic performance analytics
- **Class Details**: View teacher information and enrollment status

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: Bootstrap 5 with Replit dark theme
- **Database**: In-memory storage (easily upgradeable to PostgreSQL)
- **Icons**: Font Awesome
- **Styling**: Dual-theme system (admin green, student blue)

## Quick Start

### Prerequisites
- Python 3.11+
- Flask
- Required packages (see pyproject.toml)

### Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/edumanage-school-system.git
cd edumanage-school-system
```

2. Install dependencies:
```bash
pip install -r requirements.txt
# or if using uv:
uv sync
```

3. Set environment variable (optional):
```bash
export SESSION_SECRET="your-secret-key-here"
```

4. Run the application:
```bash
python main.py
# or
gunicorn --bind 0.0.0.0:5000 --reload main:app
```

5. Open your browser and visit `http://localhost:5000`

## Sample Data

The application comes pre-loaded with sample data:
- 4 Students (John Smith, Emma Johnson, Michael Brown, Sarah Davis)
- 4 Teachers (Dr. Alice Wilson, Prof. Robert Garcia, Ms. Jennifer Taylor, Mr. David Martinez)
- 4 Classes (Advanced Algebra, Physics Fundamentals, American Literature, World History)
- 8 Enrollments connecting students to classes
- 6 Grade records with performance tracking

## Project Structure

```
edumanage-school-system/
├── app.py                 # Main Flask application
├── main.py               # Application entry point
├── templates/            # Jinja2 templates
│   ├── home_base.html    # Base template for home page
│   ├── admin_base.html   # Base template for admin portal
│   ├── student_base.html # Base template for student portal
│   ├── home.html         # Landing page
│   ├── admin_dashboard.html
│   ├── student_portal.html
│   └── ...               # Other page templates
├── static/
│   ├── css/
│   │   └── custom.css    # Custom styling
│   └── js/
│       └── main.js       # JavaScript functionality
├── pyproject.toml        # Python dependencies
└── README.md            # This file
```

## Features in Detail

### Admin Portal Features
- **Dashboard Analytics**: View system statistics and recent activities
- **Student Management**: Add, edit, delete, and search student records
- **Teacher Profiles**: Manage teacher information and subject specializations
- **Class Scheduling**: Create classes with schedules, rooms, and capacity limits
- **Enrollment Tracking**: Monitor student enrollments across classes
- **Grade Recording**: Input and manage assignment grades with comments

### Student Portal Features
- **Subject Exploration**: Browse 8 comprehensive subjects:
  - Mathematics
  - Science
  - English Literature
  - History
  - Art
  - Physical Education
  - Computer Science
  - Music
- **Performance Analytics**: View grade distributions and overall averages
- **Class Information**: Access detailed class descriptions and teacher profiles

## Deployment

### Replit
The application is configured for easy deployment on Replit. Simply:
1. Import the repository
2. Run the application using the provided configuration

### Other Platforms
The application can be deployed on various platforms:
- **Heroku**: Use the provided Procfile configuration
- **AWS/DigitalOcean**: Deploy using gunicorn
- **Local Server**: Run with Flask development server

## Database Migration

Currently uses in-memory storage for rapid prototyping. To migrate to PostgreSQL:

1. Install PostgreSQL dependencies:
```bash
pip install psycopg2-binary
```

2. Update the database configuration in `app.py`
3. Implement database models using SQLAlchemy
4. Run migrations to create tables

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For questions or support, please open an issue on GitHub.

---

**EduManage** - Simplifying school management with modern web technology.