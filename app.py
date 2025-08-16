import os
import logging
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, session

# Configure logging
logging.basicConfig(level=logging.DEBUG)

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key-change-in-production")

# In-memory data storage with sample data
data_store = {
    'students': {
        1: {'id': 1, 'first_name': 'John', 'last_name': 'Smith', 'email': 'john.smith@student.edu', 'phone': '(555) 123-4567', 'date_of_birth': '2005-03-15', 'address': '123 Main St, Anytown USA', 'created_at': '2025-01-15 09:00:00'},
        2: {'id': 2, 'first_name': 'Emma', 'last_name': 'Johnson', 'email': 'emma.johnson@student.edu', 'phone': '(555) 234-5678', 'date_of_birth': '2005-07-22', 'address': '456 Oak Ave, Somewhere City', 'created_at': '2025-01-16 10:30:00'},
        3: {'id': 3, 'first_name': 'Michael', 'last_name': 'Brown', 'email': 'michael.brown@student.edu', 'phone': '(555) 345-6789', 'date_of_birth': '2005-11-08', 'address': '789 Pine Rd, Another Place', 'created_at': '2025-01-17 14:15:00'},
        4: {'id': 4, 'first_name': 'Sarah', 'last_name': 'Davis', 'email': 'sarah.davis@student.edu', 'phone': '(555) 456-7890', 'date_of_birth': '2005-05-12', 'address': '321 Elm St, Hometown', 'created_at': '2025-01-18 11:45:00'}
    },
    'teachers': {
        1: {'id': 1, 'first_name': 'Dr. Alice', 'last_name': 'Wilson', 'email': 'alice.wilson@school.edu', 'phone': '(555) 111-2222', 'subject': 'Mathematics', 'qualification': 'Ph.D. in Mathematics', 'created_at': '2025-01-10 08:00:00'},
        2: {'id': 2, 'first_name': 'Prof. Robert', 'last_name': 'Garcia', 'email': 'robert.garcia@school.edu', 'phone': '(555) 222-3333', 'subject': 'Science', 'qualification': 'M.S. in Physics', 'created_at': '2025-01-11 09:15:00'},
        3: {'id': 3, 'first_name': 'Ms. Jennifer', 'last_name': 'Taylor', 'email': 'jennifer.taylor@school.edu', 'phone': '(555) 333-4444', 'subject': 'English Literature', 'qualification': 'M.A. in English Literature', 'created_at': '2025-01-12 10:30:00'},
        4: {'id': 4, 'first_name': 'Mr. David', 'last_name': 'Martinez', 'email': 'david.martinez@school.edu', 'phone': '(555) 444-5555', 'subject': 'History', 'qualification': 'M.A. in History', 'created_at': '2025-01-13 13:20:00'}
    },
    'classes': {
        1: {'id': 1, 'name': 'Advanced Algebra', 'subject': 'Mathematics', 'description': 'Advanced algebraic concepts including polynomials, functions, and complex equations', 'teacher_id': 1, 'schedule': 'Mon/Wed/Fri 9:00 AM', 'room': 'Room 201', 'max_students': 25, 'created_at': '2025-01-14 08:00:00'},
        2: {'id': 2, 'name': 'Physics Fundamentals', 'subject': 'Science', 'description': 'Introduction to physics principles including mechanics, thermodynamics, and waves', 'teacher_id': 2, 'schedule': 'Tue/Thu 10:30 AM', 'room': 'Lab 101', 'max_students': 20, 'created_at': '2025-01-14 08:30:00'},
        3: {'id': 3, 'name': 'American Literature', 'subject': 'English Literature', 'description': 'Study of major American literary works from colonial period to present', 'teacher_id': 3, 'schedule': 'Mon/Wed/Fri 2:00 PM', 'room': 'Room 305', 'max_students': 30, 'created_at': '2025-01-14 09:00:00'},
        4: {'id': 4, 'name': 'World History', 'subject': 'History', 'description': 'Comprehensive overview of world civilizations and major historical events', 'teacher_id': 4, 'schedule': 'Tue/Thu 1:00 PM', 'room': 'Room 204', 'max_students': 28, 'created_at': '2025-01-14 09:30:00'}
    },
    'enrollments': {
        1: {'id': 1, 'student_id': 1, 'class_id': 1, 'enrollment_date': '2025-01-20', 'status': 'active'},
        2: {'id': 2, 'student_id': 1, 'class_id': 3, 'enrollment_date': '2025-01-20', 'status': 'active'},
        3: {'id': 3, 'student_id': 2, 'class_id': 1, 'enrollment_date': '2025-01-21', 'status': 'active'},
        4: {'id': 4, 'student_id': 2, 'class_id': 2, 'enrollment_date': '2025-01-21', 'status': 'active'},
        5: {'id': 5, 'student_id': 3, 'class_id': 2, 'enrollment_date': '2025-01-22', 'status': 'active'},
        6: {'id': 6, 'student_id': 3, 'class_id': 4, 'enrollment_date': '2025-01-22', 'status': 'active'},
        7: {'id': 7, 'student_id': 4, 'class_id': 3, 'enrollment_date': '2025-01-23', 'status': 'active'},
        8: {'id': 8, 'student_id': 4, 'class_id': 4, 'enrollment_date': '2025-01-23', 'status': 'active'}
    },
    'grades': {
        1: {'id': 1, 'student_id': 1, 'class_id': 1, 'assignment_name': 'Midterm Exam', 'grade': 88, 'max_points': 100, 'date_graded': '2025-02-01', 'comments': 'Good understanding of concepts'},
        2: {'id': 2, 'student_id': 1, 'class_id': 3, 'assignment_name': 'Essay Analysis', 'grade': 92, 'max_points': 100, 'date_graded': '2025-02-03', 'comments': 'Excellent literary analysis'},
        3: {'id': 3, 'student_id': 2, 'class_id': 1, 'assignment_name': 'Homework Set 1', 'grade': 95, 'max_points': 100, 'date_graded': '2025-01-28', 'comments': 'Outstanding work'},
        4: {'id': 4, 'student_id': 2, 'class_id': 2, 'assignment_name': 'Lab Report 1', 'grade': 87, 'max_points': 100, 'date_graded': '2025-02-02', 'comments': 'Good experimental methodology'},
        5: {'id': 5, 'student_id': 3, 'class_id': 2, 'assignment_name': 'Quiz 1', 'grade': 76, 'max_points': 100, 'date_graded': '2025-01-30', 'comments': 'Need to review wave concepts'},
        6: {'id': 6, 'student_id': 4, 'class_id': 4, 'assignment_name': 'Research Project', 'grade': 94, 'max_points': 100, 'date_graded': '2025-02-05', 'comments': 'Excellent historical research'}
    }
}

# ID counters
counters = {
    'student_id': 5,
    'teacher_id': 5,
    'class_id': 5,
    'enrollment_id': 9,
    'grade_id': 7
}

def get_next_id(entity_type):
    """Generate next ID for an entity"""
    current_id = counters[f'{entity_type}_id']
    counters[f'{entity_type}_id'] += 1
    return current_id

# Subject content data
subject_content = {
    'Mathematics': {
        'description': 'Explore the fascinating world of numbers, equations, and mathematical reasoning. From basic arithmetic to advanced calculus, mathematics forms the foundation of logical thinking and problem-solving skills essential in everyday life and various careers.',
        'topics': ['Algebra', 'Geometry', 'Calculus', 'Statistics', 'Trigonometry'],
        'benefits': 'Develops critical thinking, logical reasoning, and analytical skills'
    },
    'Science': {
        'description': 'Discover the wonders of the natural world through hands-on experiments and theoretical study. Science education encompasses physics, chemistry, biology, and earth sciences, fostering curiosity and understanding of how our universe works.',
        'topics': ['Physics', 'Chemistry', 'Biology', 'Earth Science', 'Environmental Science'],
        'benefits': 'Enhances observation skills, scientific method understanding, and environmental awareness'
    },
    'English Literature': {
        'description': 'Journey through the rich tapestry of human expression and storytelling. English Literature explores classic and contemporary works, developing reading comprehension, writing skills, and cultural literacy essential for effective communication.',
        'topics': ['Classic Literature', 'Poetry', 'Creative Writing', 'Grammar', 'Literary Analysis'],
        'benefits': 'Improves communication, cultural understanding, and creative expression'
    },
    'History': {
        'description': 'Travel through time to understand human civilization, culture, and the events that shaped our modern world. History education provides context for current events and develops critical thinking about cause and effect relationships.',
        'topics': ['World History', 'American History', 'Ancient Civilizations', 'Modern History', 'Historical Analysis'],
        'benefits': 'Builds cultural awareness, critical thinking, and understanding of societal development'
    },
    'Art': {
        'description': 'Express creativity and develop aesthetic appreciation through various artistic mediums. Art education encompasses drawing, painting, sculpture, and digital arts, fostering creativity and visual literacy in our increasingly visual world.',
        'topics': ['Drawing', 'Painting', 'Sculpture', 'Digital Art', 'Art History'],
        'benefits': 'Enhances creativity, visual-spatial skills, and self-expression'
    },
    'Physical Education': {
        'description': 'Promote physical fitness, teamwork, and healthy lifestyle habits through sports and exercise. Physical education develops motor skills, coordination, and understanding of the importance of regular physical activity for overall well-being.',
        'topics': ['Team Sports', 'Individual Fitness', 'Health Education', 'Motor Skills', 'Nutrition'],
        'benefits': 'Improves physical health, teamwork skills, and promotes lifelong fitness habits'
    },
    'Computer Science': {
        'description': 'Enter the digital age with programming, algorithms, and technology literacy. Computer science education prepares students for the modern workforce by developing computational thinking and technical skills essential in our technology-driven society.',
        'topics': ['Programming', 'Web Development', 'Algorithms', 'Data Structures', 'Digital Literacy'],
        'benefits': 'Develops logical thinking, problem-solving, and prepares for technology careers'
    },
    'Music': {
        'description': 'Explore the universal language of music through performance, theory, and appreciation. Music education develops auditory skills, cultural awareness, and provides an outlet for creative expression while building discipline and perseverance.',
        'topics': ['Music Theory', 'Instrumental Performance', 'Vocal Training', 'Music History', 'Composition'],
        'benefits': 'Enhances cognitive development, cultural appreciation, and creative expression'
    }
}

@app.route('/')
def home():
    """Home page with platform overview"""
    stats = {
        'total_students': len(data_store['students']),
        'total_teachers': len(data_store['teachers']),
        'total_classes': len(data_store['classes']),
        'total_enrollments': len(data_store['enrollments'])
    }
    return render_template('home.html', stats=stats)

@app.route('/admin')
def admin_dashboard():
    """Admin dashboard with overview statistics"""
    stats = {
        'total_students': len(data_store['students']),
        'total_teachers': len(data_store['teachers']),
        'total_classes': len(data_store['classes']),
        'total_enrollments': len(data_store['enrollments'])
    }
    
    # Recent activities (last 5 students and classes added)
    recent_students = list(data_store['students'].values())[-5:] if data_store['students'] else []
    recent_classes = list(data_store['classes'].values())[-5:] if data_store['classes'] else []
    
    return render_template('admin_dashboard.html', stats=stats, 
                         recent_students=recent_students, recent_classes=recent_classes)

@app.route('/student-portal')
def student_portal():
    """Student portal with available classes"""
    classes_list = []
    
    for class_data in data_store['classes'].values():
        # Add teacher name to class data
        teacher_name = "No Teacher Assigned"
        if class_data['teacher_id'] and class_data['teacher_id'] in data_store['teachers']:
            teacher = data_store['teachers'][class_data['teacher_id']]
            teacher_name = f"{teacher['first_name']} {teacher['last_name']}"
        
        class_with_teacher = class_data.copy()
        class_with_teacher['teacher_name'] = teacher_name
        
        # Count enrolled students
        enrolled_count = sum(1 for enrollment in data_store['enrollments'].values() 
                           if enrollment['class_id'] == class_data['id'])
        class_with_teacher['enrolled_count'] = enrolled_count
        
        # Add subject content if available
        if class_data['subject'] in subject_content:
            class_with_teacher['description'] = subject_content[class_data['subject']]['description']
        elif not class_with_teacher.get('description'):
            class_with_teacher['description'] = 'Comprehensive study of ' + class_data['subject']
        
        classes_list.append(class_with_teacher)
    
    return render_template('student_portal.html', classes=classes_list)

@app.route('/subjects')
def view_all_subjects():
    """Display all subjects with detailed information"""
    return render_template('subjects.html', subjects=subject_content)

@app.route('/class/<int:class_id>/details')
def view_class_details(class_id):
    """View detailed information about a specific class"""
    if class_id not in data_store['classes']:
        flash('Class not found.', 'error')
        return redirect(url_for('student_portal'))
    
    class_data = data_store['classes'][class_id].copy()
    
    # Add teacher information
    teacher_name = "No Teacher Assigned"
    teacher_info = None
    if class_data['teacher_id'] and class_data['teacher_id'] in data_store['teachers']:
        teacher = data_store['teachers'][class_data['teacher_id']]
        teacher_name = f"{teacher['first_name']} {teacher['last_name']}"
        teacher_info = teacher
    
    class_data['teacher_name'] = teacher_name
    class_data['teacher_info'] = teacher_info
    
    # Count enrolled students
    enrolled_count = sum(1 for enrollment in data_store['enrollments'].values() 
                       if enrollment['class_id'] == class_id)
    class_data['enrolled_count'] = enrolled_count
    
    # Add subject content
    if class_data['subject'] in subject_content:
        class_data['subject_content'] = subject_content[class_data['subject']]
    
    # Get enrolled students
    enrolled_students = []
    for enrollment in data_store['enrollments'].values():
        if enrollment['class_id'] == class_id and enrollment['student_id'] in data_store['students']:
            student = data_store['students'][enrollment['student_id']].copy()
            student['enrollment_date'] = enrollment['enrollment_date']
            enrolled_students.append(student)
    
    return render_template('class_details.html', class_data=class_data, enrolled_students=enrolled_students)

@app.route('/student-grades')
def student_grades():
    """Display grades for student portal"""
    grades_list = []
    
    for grade in data_store['grades'].values():
        # Add student and class names
        student_name = "Unknown Student"
        if grade['student_id'] in data_store['students']:
            student = data_store['students'][grade['student_id']]
            student_name = f"{student['first_name']} {student['last_name']}"
        
        class_name = "Unknown Class"
        if grade['class_id'] in data_store['classes']:
            class_name = data_store['classes'][grade['class_id']]['name']
        
        grade_with_names = grade.copy()
        grade_with_names['student_name'] = student_name
        grade_with_names['class_name'] = class_name
        
        grades_list.append(grade_with_names)
    
    return render_template('student_grades.html', grades=grades_list)

# Student routes
@app.route('/students')
def students():
    """Display all students with search functionality"""
    search_query = request.args.get('search', '').lower()
    students_list = list(data_store['students'].values())
    
    if search_query:
        students_list = [s for s in students_list if 
                        search_query in s['first_name'].lower() or 
                        search_query in s['last_name'].lower() or 
                        search_query in s['email'].lower()]
    
    return render_template('students.html', students=students_list, search_query=search_query)

@app.route('/students/add', methods=['GET', 'POST'])
def add_student():
    """Add new student"""
    if request.method == 'POST':
        student_data = {
            'id': get_next_id('student'),
            'first_name': request.form['first_name'].strip(),
            'last_name': request.form['last_name'].strip(),
            'email': request.form['email'].strip(),
            'phone': request.form['phone'].strip(),
            'date_of_birth': request.form['date_of_birth'],
            'address': request.form['address'].strip(),
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        # Basic validation
        if not all([student_data['first_name'], student_data['last_name'], student_data['email']]):
            flash('First name, last name, and email are required.', 'error')
            return render_template('student_form.html', student=student_data)
        
        # Check for duplicate email
        for existing_student in data_store['students'].values():
            if existing_student['email'].lower() == student_data['email'].lower():
                flash('A student with this email already exists.', 'error')
                return render_template('student_form.html', student=student_data)
        
        data_store['students'][student_data['id']] = student_data
        flash(f'Student {student_data["first_name"]} {student_data["last_name"]} added successfully!', 'success')
        return redirect(url_for('students'))
    
    return render_template('student_form.html', student=None)

@app.route('/students/edit/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):
    """Edit existing student"""
    if student_id not in data_store['students']:
        flash('Student not found.', 'error')
        return redirect(url_for('students'))
    
    student = data_store['students'][student_id]
    
    if request.method == 'POST':
        # Update student data
        student['first_name'] = request.form['first_name'].strip()
        student['last_name'] = request.form['last_name'].strip()
        student['email'] = request.form['email'].strip()
        student['phone'] = request.form['phone'].strip()
        student['date_of_birth'] = request.form['date_of_birth']
        student['address'] = request.form['address'].strip()
        
        # Basic validation
        if not all([student['first_name'], student['last_name'], student['email']]):
            flash('First name, last name, and email are required.', 'error')
            return render_template('student_form.html', student=student)
        
        # Check for duplicate email (excluding current student)
        for sid, existing_student in data_store['students'].items():
            if sid != student_id and existing_student['email'].lower() == student['email'].lower():
                flash('A student with this email already exists.', 'error')
                return render_template('student_form.html', student=student)
        
        flash(f'Student {student["first_name"]} {student["last_name"]} updated successfully!', 'success')
        return redirect(url_for('students'))
    
    return render_template('student_form.html', student=student)

@app.route('/students/delete/<int:student_id>')
def delete_student(student_id):
    """Delete student"""
    if student_id in data_store['students']:
        student_name = f"{data_store['students'][student_id]['first_name']} {data_store['students'][student_id]['last_name']}"
        del data_store['students'][student_id]
        
        # Remove related enrollments and grades
        enrollments_to_remove = [eid for eid, enrollment in data_store['enrollments'].items() 
                               if enrollment['student_id'] == student_id]
        for eid in enrollments_to_remove:
            del data_store['enrollments'][eid]
        
        grades_to_remove = [gid for gid, grade in data_store['grades'].items() 
                          if grade['student_id'] == student_id]
        for gid in grades_to_remove:
            del data_store['grades'][gid]
        
        flash(f'Student {student_name} deleted successfully!', 'success')
    else:
        flash('Student not found.', 'error')
    
    return redirect(url_for('students'))

# Teacher routes
@app.route('/teachers')
def teachers():
    """Display all teachers"""
    search_query = request.args.get('search', '').lower()
    teachers_list = list(data_store['teachers'].values())
    
    if search_query:
        teachers_list = [t for t in teachers_list if 
                        search_query in t['first_name'].lower() or 
                        search_query in t['last_name'].lower() or 
                        search_query in t['email'].lower() or
                        search_query in t['subject'].lower()]
    
    return render_template('teachers.html', teachers=teachers_list, search_query=search_query)

@app.route('/teachers/add', methods=['GET', 'POST'])
def add_teacher():
    """Add new teacher"""
    if request.method == 'POST':
        teacher_data = {
            'id': get_next_id('teacher'),
            'first_name': request.form['first_name'].strip(),
            'last_name': request.form['last_name'].strip(),
            'email': request.form['email'].strip(),
            'phone': request.form['phone'].strip(),
            'subject': request.form['subject'].strip(),
            'qualification': request.form['qualification'].strip(),
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        # Basic validation
        if not all([teacher_data['first_name'], teacher_data['last_name'], 
                   teacher_data['email'], teacher_data['subject']]):
            flash('First name, last name, email, and subject are required.', 'error')
            return render_template('teacher_form.html', teacher=teacher_data)
        
        # Check for duplicate email
        for existing_teacher in data_store['teachers'].values():
            if existing_teacher['email'].lower() == teacher_data['email'].lower():
                flash('A teacher with this email already exists.', 'error')
                return render_template('teacher_form.html', teacher=teacher_data)
        
        data_store['teachers'][teacher_data['id']] = teacher_data
        flash(f'Teacher {teacher_data["first_name"]} {teacher_data["last_name"]} added successfully!', 'success')
        return redirect(url_for('teachers'))
    
    return render_template('teacher_form.html', teacher=None)

@app.route('/teachers/edit/<int:teacher_id>', methods=['GET', 'POST'])
def edit_teacher(teacher_id):
    """Edit existing teacher"""
    if teacher_id not in data_store['teachers']:
        flash('Teacher not found.', 'error')
        return redirect(url_for('teachers'))
    
    teacher = data_store['teachers'][teacher_id]
    
    if request.method == 'POST':
        # Update teacher data
        teacher['first_name'] = request.form['first_name'].strip()
        teacher['last_name'] = request.form['last_name'].strip()
        teacher['email'] = request.form['email'].strip()
        teacher['phone'] = request.form['phone'].strip()
        teacher['subject'] = request.form['subject'].strip()
        teacher['qualification'] = request.form['qualification'].strip()
        
        # Basic validation
        if not all([teacher['first_name'], teacher['last_name'], 
                   teacher['email'], teacher['subject']]):
            flash('First name, last name, email, and subject are required.', 'error')
            return render_template('teacher_form.html', teacher=teacher)
        
        # Check for duplicate email (excluding current teacher)
        for tid, existing_teacher in data_store['teachers'].items():
            if tid != teacher_id and existing_teacher['email'].lower() == teacher['email'].lower():
                flash('A teacher with this email already exists.', 'error')
                return render_template('teacher_form.html', teacher=teacher)
        
        flash(f'Teacher {teacher["first_name"]} {teacher["last_name"]} updated successfully!', 'success')
        return redirect(url_for('teachers'))
    
    return render_template('teacher_form.html', teacher=teacher)

@app.route('/teachers/delete/<int:teacher_id>')
def delete_teacher(teacher_id):
    """Delete teacher"""
    if teacher_id in data_store['teachers']:
        teacher_name = f"{data_store['teachers'][teacher_id]['first_name']} {data_store['teachers'][teacher_id]['last_name']}"
        del data_store['teachers'][teacher_id]
        
        # Update classes to remove teacher assignment
        for class_data in data_store['classes'].values():
            if class_data['teacher_id'] == teacher_id:
                class_data['teacher_id'] = None
        
        flash(f'Teacher {teacher_name} deleted successfully!', 'success')
    else:
        flash('Teacher not found.', 'error')
    
    return redirect(url_for('teachers'))

# Class routes
@app.route('/classes')
def classes():
    """Display all classes"""
    search_query = request.args.get('search', '').lower()
    classes_list = []
    
    for class_data in data_store['classes'].values():
        # Add teacher name to class data
        teacher_name = "No Teacher Assigned"
        if class_data['teacher_id'] and class_data['teacher_id'] in data_store['teachers']:
            teacher = data_store['teachers'][class_data['teacher_id']]
            teacher_name = f"{teacher['first_name']} {teacher['last_name']}"
        
        class_with_teacher = class_data.copy()
        class_with_teacher['teacher_name'] = teacher_name
        
        # Count enrolled students
        enrolled_count = sum(1 for enrollment in data_store['enrollments'].values() 
                           if enrollment['class_id'] == class_data['id'])
        class_with_teacher['enrolled_count'] = enrolled_count
        
        classes_list.append(class_with_teacher)
    
    if search_query:
        classes_list = [c for c in classes_list if 
                       search_query in c['name'].lower() or 
                       search_query in c['subject'].lower() or
                       search_query in c['teacher_name'].lower()]
    
    return render_template('classes.html', classes=classes_list, search_query=search_query)

@app.route('/classes/add', methods=['GET', 'POST'])
def add_class():
    """Add new class"""
    teachers_list = list(data_store['teachers'].values())
    
    if request.method == 'POST':
        teacher_id = request.form.get('teacher_id')
        if teacher_id:
            teacher_id = int(teacher_id)
        else:
            teacher_id = None
            
        class_data = {
            'id': get_next_id('class'),
            'name': request.form['name'].strip(),
            'subject': request.form['subject'].strip(),
            'description': request.form['description'].strip(),
            'teacher_id': teacher_id,
            'schedule': request.form['schedule'].strip(),
            'room': request.form['room'].strip(),
            'max_students': int(request.form['max_students']) if request.form['max_students'] else 30,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        # Basic validation
        if not all([class_data['name'], class_data['subject']]):
            flash('Class name and subject are required.', 'error')
            return render_template('class_form.html', class_data=class_data, teachers=teachers_list)
        
        # Check for duplicate class name
        for existing_class in data_store['classes'].values():
            if existing_class['name'].lower() == class_data['name'].lower():
                flash('A class with this name already exists.', 'error')
                return render_template('class_form.html', class_data=class_data, teachers=teachers_list)
        
        data_store['classes'][class_data['id']] = class_data
        flash(f'Class {class_data["name"]} added successfully!', 'success')
        return redirect(url_for('classes'))
    
    return render_template('class_form.html', class_data=None, teachers=teachers_list)

@app.route('/classes/edit/<int:class_id>', methods=['GET', 'POST'])
def edit_class(class_id):
    """Edit existing class"""
    if class_id not in data_store['classes']:
        flash('Class not found.', 'error')
        return redirect(url_for('classes'))
    
    class_data = data_store['classes'][class_id]
    teachers_list = list(data_store['teachers'].values())
    
    if request.method == 'POST':
        teacher_id = request.form.get('teacher_id')
        if teacher_id:
            teacher_id = int(teacher_id)
        else:
            teacher_id = None
            
        # Update class data
        class_data['name'] = request.form['name'].strip()
        class_data['subject'] = request.form['subject'].strip()
        class_data['description'] = request.form['description'].strip()
        class_data['teacher_id'] = teacher_id
        class_data['schedule'] = request.form['schedule'].strip()
        class_data['room'] = request.form['room'].strip()
        class_data['max_students'] = int(request.form['max_students']) if request.form['max_students'] else 30
        
        # Basic validation
        if not all([class_data['name'], class_data['subject']]):
            flash('Class name and subject are required.', 'error')
            return render_template('class_form.html', class_data=class_data, teachers=teachers_list)
        
        # Check for duplicate class name (excluding current class)
        for cid, existing_class in data_store['classes'].items():
            if cid != class_id and existing_class['name'].lower() == class_data['name'].lower():
                flash('A class with this name already exists.', 'error')
                return render_template('class_form.html', class_data=class_data, teachers=teachers_list)
        
        flash(f'Class {class_data["name"]} updated successfully!', 'success')
        return redirect(url_for('classes'))
    
    return render_template('class_form.html', class_data=class_data, teachers=teachers_list)

@app.route('/classes/delete/<int:class_id>')
def delete_class(class_id):
    """Delete class"""
    if class_id in data_store['classes']:
        class_name = data_store['classes'][class_id]['name']
        del data_store['classes'][class_id]
        
        # Remove related enrollments and grades
        enrollments_to_remove = [eid for eid, enrollment in data_store['enrollments'].items() 
                               if enrollment['class_id'] == class_id]
        for eid in enrollments_to_remove:
            del data_store['enrollments'][eid]
        
        grades_to_remove = [gid for gid, grade in data_store['grades'].items() 
                          if grade['class_id'] == class_id]
        for gid in grades_to_remove:
            del data_store['grades'][gid]
        
        flash(f'Class {class_name} deleted successfully!', 'success')
    else:
        flash('Class not found.', 'error')
    
    return redirect(url_for('classes'))

# Enrollment routes
@app.route('/enrollments')
def enrollments():
    """Display all enrollments"""
    enrollments_list = []
    
    for enrollment in data_store['enrollments'].values():
        # Add student and class names
        student_name = "Unknown Student"
        if enrollment['student_id'] in data_store['students']:
            student = data_store['students'][enrollment['student_id']]
            student_name = f"{student['first_name']} {student['last_name']}"
        
        class_name = "Unknown Class"
        if enrollment['class_id'] in data_store['classes']:
            class_name = data_store['classes'][enrollment['class_id']]['name']
        
        enrollment_with_names = enrollment.copy()
        enrollment_with_names['student_name'] = student_name
        enrollment_with_names['class_name'] = class_name
        
        enrollments_list.append(enrollment_with_names)
    
    students_list = list(data_store['students'].values())
    classes_list = list(data_store['classes'].values())
    
    return render_template('enrollments.html', enrollments=enrollments_list, 
                         students=students_list, classes=classes_list)

@app.route('/enrollments/add', methods=['POST'])
def add_enrollment():
    """Add new enrollment"""
    student_id = int(request.form['student_id'])
    class_id = int(request.form['class_id'])
    
    # Check if student and class exist
    if student_id not in data_store['students']:
        flash('Student not found.', 'error')
        return redirect(url_for('enrollments'))
    
    if class_id not in data_store['classes']:
        flash('Class not found.', 'error')
        return redirect(url_for('enrollments'))
    
    # Check if already enrolled
    for enrollment in data_store['enrollments'].values():
        if enrollment['student_id'] == student_id and enrollment['class_id'] == class_id:
            flash('Student is already enrolled in this class.', 'error')
            return redirect(url_for('enrollments'))
    
    # Check class capacity
    class_data = data_store['classes'][class_id]
    current_enrollments = sum(1 for enrollment in data_store['enrollments'].values() 
                            if enrollment['class_id'] == class_id)
    
    if current_enrollments >= class_data['max_students']:
        flash('Class is at maximum capacity.', 'error')
        return redirect(url_for('enrollments'))
    
    enrollment_data = {
        'id': get_next_id('enrollment'),
        'student_id': student_id,
        'class_id': class_id,
        'enrollment_date': datetime.now().strftime('%Y-%m-%d'),
        'status': 'active'
    }
    
    data_store['enrollments'][enrollment_data['id']] = enrollment_data
    
    student_name = f"{data_store['students'][student_id]['first_name']} {data_store['students'][student_id]['last_name']}"
    class_name = data_store['classes'][class_id]['name']
    flash(f'{student_name} enrolled in {class_name} successfully!', 'success')
    
    return redirect(url_for('enrollments'))

@app.route('/enrollments/delete/<int:enrollment_id>')
def delete_enrollment(enrollment_id):
    """Delete enrollment"""
    if enrollment_id in data_store['enrollments']:
        enrollment = data_store['enrollments'][enrollment_id]
        
        # Get names for flash message
        student_name = "Unknown Student"
        if enrollment['student_id'] in data_store['students']:
            student = data_store['students'][enrollment['student_id']]
            student_name = f"{student['first_name']} {student['last_name']}"
        
        class_name = "Unknown Class"
        if enrollment['class_id'] in data_store['classes']:
            class_name = data_store['classes'][enrollment['class_id']]['name']
        
        del data_store['enrollments'][enrollment_id]
        
        # Remove related grades
        grades_to_remove = [gid for gid, grade in data_store['grades'].items() 
                          if grade['student_id'] == enrollment['student_id'] and 
                             grade['class_id'] == enrollment['class_id']]
        for gid in grades_to_remove:
            del data_store['grades'][gid]
        
        flash(f'{student_name} unenrolled from {class_name} successfully!', 'success')
    else:
        flash('Enrollment not found.', 'error')
    
    return redirect(url_for('enrollments'))

# Grade routes
@app.route('/grades')
def grades():
    """Display all grades"""
    grades_list = []
    
    for grade in data_store['grades'].values():
        # Add student and class names
        student_name = "Unknown Student"
        if grade['student_id'] in data_store['students']:
            student = data_store['students'][grade['student_id']]
            student_name = f"{student['first_name']} {student['last_name']}"
        
        class_name = "Unknown Class"
        if grade['class_id'] in data_store['classes']:
            class_name = data_store['classes'][grade['class_id']]['name']
        
        grade_with_names = grade.copy()
        grade_with_names['student_name'] = student_name
        grade_with_names['class_name'] = class_name
        
        grades_list.append(grade_with_names)
    
    # Get enrolled students for dropdown
    enrolled_combinations = []
    for enrollment in data_store['enrollments'].values():
        if enrollment['student_id'] in data_store['students'] and enrollment['class_id'] in data_store['classes']:
            student = data_store['students'][enrollment['student_id']]
            class_data = data_store['classes'][enrollment['class_id']]
            enrolled_combinations.append({
                'student_id': enrollment['student_id'],
                'class_id': enrollment['class_id'],
                'student_name': f"{student['first_name']} {student['last_name']}",
                'class_name': class_data['name']
            })
    
    return render_template('grades.html', grades=grades_list, enrolled_combinations=enrolled_combinations)

@app.route('/grades/add', methods=['GET', 'POST'])
def add_grade():
    """Add new grade"""
    enrolled_combinations = []
    for enrollment in data_store['enrollments'].values():
        if enrollment['student_id'] in data_store['students'] and enrollment['class_id'] in data_store['classes']:
            student = data_store['students'][enrollment['student_id']]
            class_data = data_store['classes'][enrollment['class_id']]
            enrolled_combinations.append({
                'student_id': enrollment['student_id'],
                'class_id': enrollment['class_id'],
                'student_name': f"{student['first_name']} {student['last_name']}",
                'class_name': class_data['name']
            })
    
    if request.method == 'POST':
        student_id = int(request.form['student_id'])
        class_id = int(request.form['class_id'])
        
        # Verify enrollment exists
        enrollment_exists = any(enrollment['student_id'] == student_id and enrollment['class_id'] == class_id 
                              for enrollment in data_store['enrollments'].values())
        
        if not enrollment_exists:
            flash('Student is not enrolled in this class.', 'error')
            return render_template('grade_form.html', grade=None, enrolled_combinations=enrolled_combinations)
        
        grade_data = {
            'id': get_next_id('grade'),
            'student_id': student_id,
            'class_id': class_id,
            'assignment_name': request.form['assignment_name'].strip(),
            'grade': float(request.form['grade']),
            'max_points': float(request.form['max_points']),
            'date_graded': request.form['date_graded'],
            'comments': request.form['comments'].strip(),
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        # Basic validation
        if not all([grade_data['assignment_name'], str(grade_data['grade']), str(grade_data['max_points'])]):
            flash('Assignment name, grade, and max points are required.', 'error')
            return render_template('grade_form.html', grade=grade_data, enrolled_combinations=enrolled_combinations)
        
        if grade_data['grade'] < 0 or grade_data['grade'] > grade_data['max_points']:
            flash('Grade must be between 0 and max points.', 'error')
            return render_template('grade_form.html', grade=grade_data, enrolled_combinations=enrolled_combinations)
        
        data_store['grades'][grade_data['id']] = grade_data
        
        student_name = f"{data_store['students'][student_id]['first_name']} {data_store['students'][student_id]['last_name']}"
        flash(f'Grade for {student_name} added successfully!', 'success')
        return redirect(url_for('grades'))
    
    return render_template('grade_form.html', grade=None, enrolled_combinations=enrolled_combinations)

@app.route('/grades/edit/<int:grade_id>', methods=['GET', 'POST'])
def edit_grade(grade_id):
    """Edit existing grade"""
    if grade_id not in data_store['grades']:
        flash('Grade not found.', 'error')
        return redirect(url_for('grades'))
    
    grade = data_store['grades'][grade_id]
    
    enrolled_combinations = []
    for enrollment in data_store['enrollments'].values():
        if enrollment['student_id'] in data_store['students'] and enrollment['class_id'] in data_store['classes']:
            student = data_store['students'][enrollment['student_id']]
            class_data = data_store['classes'][enrollment['class_id']]
            enrolled_combinations.append({
                'student_id': enrollment['student_id'],
                'class_id': enrollment['class_id'],
                'student_name': f"{student['first_name']} {student['last_name']}",
                'class_name': class_data['name']
            })
    
    if request.method == 'POST':
        # Update grade data
        grade['assignment_name'] = request.form['assignment_name'].strip()
        grade['grade'] = float(request.form['grade'])
        grade['max_points'] = float(request.form['max_points'])
        grade['date_graded'] = request.form['date_graded']
        grade['comments'] = request.form['comments'].strip()
        
        # Basic validation
        if not all([grade['assignment_name'], str(grade['grade']), str(grade['max_points'])]):
            flash('Assignment name, grade, and max points are required.', 'error')
            return render_template('grade_form.html', grade=grade, enrolled_combinations=enrolled_combinations)
        
        if grade['grade'] < 0 or grade['grade'] > grade['max_points']:
            flash('Grade must be between 0 and max points.', 'error')
            return render_template('grade_form.html', grade=grade, enrolled_combinations=enrolled_combinations)
        
        student_name = f"{data_store['students'][grade['student_id']]['first_name']} {data_store['students'][grade['student_id']]['last_name']}"
        flash(f'Grade for {student_name} updated successfully!', 'success')
        return redirect(url_for('grades'))
    
    return render_template('grade_form.html', grade=grade, enrolled_combinations=enrolled_combinations)

@app.route('/grades/delete/<int:grade_id>')
def delete_grade(grade_id):
    """Delete grade"""
    if grade_id in data_store['grades']:
        grade = data_store['grades'][grade_id]
        student_name = f"{data_store['students'][grade['student_id']]['first_name']} {data_store['students'][grade['student_id']]['last_name']}"
        assignment_name = grade['assignment_name']
        
        del data_store['grades'][grade_id]
        flash(f'Grade for {student_name} - {assignment_name} deleted successfully!', 'success')
    else:
        flash('Grade not found.', 'error')
    
    return redirect(url_for('grades'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
