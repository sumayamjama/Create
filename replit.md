# EduManage - School Management System

## Overview

A comprehensive Flask-based web application with dual interfaces: an administrative portal for school management and a student portal for learning engagement. The system features separate user experiences, detailed subject content, and complete CRUD operations for educational data management.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Architecture
- **Framework**: Flask web application with Python
- **Data Storage**: In-memory data structures using dictionaries for rapid prototyping
- **Session Management**: Flask sessions with configurable secret key
- **Routing**: RESTful URL patterns for entity management
- **ID Generation**: Sequential ID counters for each entity type

### Frontend Architecture
- **Template Engine**: Jinja2 templates with dual inheritance system (admin_base.html, student_base.html, base.html)
- **CSS Framework**: Bootstrap 5 with Replit dark theme
- **Icons**: Font Awesome for consistent iconography
- **JavaScript**: Vanilla JavaScript for form validation, tooltips, and UX enhancements
- **Responsive Design**: Mobile-first approach with Bootstrap grid system
- **Dual Interface**: Separate admin and student portals with distinct navigation and styling

### Data Model
- **Students**: Personal information, contact details, date of birth
- **Teachers**: Professional information including subject specialization
- **Classes**: Course details with teacher assignment
- **Enrollments**: Many-to-many relationship between students and classes
- **Grades**: Assignment-based grading with percentage calculations

### Key Features
- **Home Page**: Platform overview with feature highlights and portal selection
- **Admin Dashboard**: Statistical overview with management tools and recent activities
- **Student Portal**: Class browsing, detailed subject information, and grade viewing
- **Dual Navigation**: Separate admin (green) and student (blue) interfaces
- **Subject Content**: Rich educational content with topics, descriptions, and benefits
- **Search**: Text-based search across all major entities (admin only)
- **Form Validation**: Client-side and server-side validation
- **CRUD Operations**: Complete create, read, update, delete functionality (admin only)
- **Grade Analytics**: Student performance tracking with percentage calculations
- **Responsive UI**: Mobile-friendly interface with consistent navigation

## External Dependencies

### Frontend Dependencies
- **Bootstrap CSS**: Dark theme variant hosted on CDN
- **Font Awesome**: Icon library for UI elements
- **Bootstrap JavaScript**: For interactive components and form validation

### Python Dependencies
- **Flask**: Core web framework
- **Jinja2**: Template engine (included with Flask)
- **Werkzeug**: WSGI utilities (included with Flask)

### Development Tools
- **Python Logging**: Built-in logging for debugging
- **Flask Debug Mode**: Development server with auto-reload
- **Environment Variables**: Configuration through SESSION_SECRET

## Recent Changes (August 2025)

### Major Architecture Update
- **Dual Portal System**: Separated admin and student interfaces with distinct navigation and styling
- **Subject Content System**: Added comprehensive educational content for 8 subjects (Mathematics, Science, English Literature, History, Art, Physical Education, Computer Science, Music)
- **Enhanced Student Experience**: Created dedicated student portal with class details, subject browsing, and grade viewing
- **Template Hierarchy**: Implemented three-tier template system (base.html, admin_base.html, student_base.html)
- **Route Reorganization**: Updated URL structure to support dual interfaces (/admin, /student-portal, /subjects)

### New Student Features
- Subject catalog with detailed descriptions, topics, and benefits
- Class detail pages with teacher information and enrollment status
- Personal grade tracking with performance analytics
- Intuitive navigation focused on learning rather than administration

### Admin Portal Enhancements
- Green-themed admin interface distinct from student portal
- Streamlined administrative workflows
- Quick access to all management functions
- Maintained all existing CRUD operations

Note: The current implementation uses in-memory storage, making it suitable for development and demonstration purposes. The architecture supports easy migration to persistent database storage.