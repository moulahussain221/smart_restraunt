# Student Management Application

A comprehensive Django-based Student Management System with the following features:

## Features

### 1. Student Management
- Add, edit, delete students
- Automatic sorting in ascending order by name/roll number
- Student profile with contact information

### 2. Attendance Management
- Daily attendance marking
- Track attendance by subject
- Calculate average attendance percentage
- **70% threshold alert** - highlights students below 70% attendance

### 3. Subject Management
- Create and manage subjects
- Assign students to subjects
- Subject-wise attendance tracking

### 4. File Upload System
- Subject-wise file uploads
- File management for study materials
- View files by subject
- Uploaded files visible in student dashboard

### 5. Student Dashboard
- Overview of all students
- Attendance statistics (above/below 70%)
- Recent uploads
- Quick actions for all operations

## Tech Stack
- **Backend**: Django 4.x
- **Database**: SQLite3
- **Frontend**: Bootstrap 5
- **Authentication**: Django Auth

## Installation & Setup

### Prerequisites
- Python 3.8+
- Django 4.x

### Setup Steps

1. **Navigate to project directory:**
   ```bash
   cd myproject
   ```

2. **Activate virtual environment:**
   ```bash
   # Windows
   ..\.venv\Scripts\activate
   
   # Linux/Mac
   source ../venv/bin/activate
   ```

3. **Run migrations:**
   ```bash
   python manage.py makemigrations students
   python manage.py migrate
   ```

4. **Create superuser (optional):**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run development server:**
   ```bash
   python manage.py runserver 8080
   ```

6. **Access the application:**
   - Main app: http://127.0.0.1:8080/students/dashboard/
   - Admin panel: http://127.0.0.1:8000/admin/

## URL Endpoints

| Feature | URL |
|---------|-----|
| Dashboard | `/students/dashboard/` |
| Student List | `/students/students/` |
| Add Student | `/students/student/new/` |
| Subject List | `/students/subjects/` |
| Add Subject | `/students/subject/new/` |
| Attendance | `/students/attendance/` |
| Upload File | `/students/upload/` |
| Files by Subject | `/students/files/<subject_id>/` |
| Attendance Report | `/students/attendance/report/` |

## GitHub Upload Instructions

### Option 1: Using GitHub CLI (Recommended)

1. **Install GitHub CLI:**
   ```bash
   # Windows (using winget)
   winget install GitHub.cli
   
   # Or download from: https://github.com/cli/cli#installation
   ```

2. **Authenticate with GitHub:**
   ```bash
   gh auth login
   ```

3. **Create a new repository on GitHub:**
   ```bash
   gh repo create student-management-app --public --source=. --push
   ```
   
   Or if you already created a repository on GitHub:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git branch -M main
   git push -u origin main
   ```

### Option 2: Using Git directly

1. Create a new repository on GitHub.com
2. Run these commands:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git branch -M main
   git push -u origin main
   ```

## Project Structure

```
kub24cse668/
├── myproject/
│   ├── students/          # Student management app
│   │   ├── models.py      # Student, Subject, Attendance, UploadedFile models
│   │   ├── views.py       # All CRUD and dashboard views
│   │   ├── forms.py       # Forms for all models
│   │   ├── urls.py        # URL routing
│   │   ├── admin.py       # Admin configuration
│   │   └── templates/     # HTML templates
│   ├── store/             # E-commerce app (existing)
│   ├── tasks/             # Task management app (existing)
│   └── myproject/         # Django project settings
├── templates/              # Base templates
├── .gitignore
└── README.md
```

## Screenshots

The dashboard includes:
- Total students count
- Students above/below 70% attendance
- Quick action buttons
- Students list with attendance percentage
- Recent uploads
- Recent attendance records

## License

MIT License

## Author

Created for kub24cse668 course project

