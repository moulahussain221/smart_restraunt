from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Subject(models.Model):
    """Subject model for academic subjects."""
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.code})"


class Student(models.Model):
    """Student model with personal information."""
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True, related_name='student_profile')
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=50, unique=True)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)
    photo = models.ImageField(upload_to='students/photos/', blank=True, null=True)
    subjects = models.ManyToManyField(Subject, blank=True, related_name='students')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['first_name', 'last_name']  # Ascending order by name

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.roll_number})"
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def attendance_percentage(self):
        """Calculate overall attendance percentage."""
        attendances = self.attendances.all()
        if not attendances.exists():
            return 0
        total = attendances.count()
        present = attendances.filter(status='present').count()
        return round((present / total) * 100, 2) if total > 0 else 0
    
    @property
    def is_below_70_percent(self):
        """Check if attendance is below 70%."""
        return self.attendance_percentage < 70
    
    @property
    def attendance_by_subject(self):
        """Get attendance percentage by subject."""
        result = {}
        for subject in self.subjects.all():
            subject_attendances = self.attendances.filter(subject=subject)
            if subject_attendances.exists():
                total = subject_attendances.count()
                present = subject_attendances.filter(status='present').count()
                result[subject.id] = {
                    'subject': subject,
                    'total': total,
                    'present': present,
                    'percentage': round((present / total) * 100, 2) if total > 0 else 0
                }
        return result


class Attendance(models.Model):
    """Attendance model for tracking student attendance."""
    STATUS_CHOICES = [
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
        ('excused', 'Excused'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendances')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='present')
    remarks = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', 'student__first_name']
        unique_together = ['student', 'subject', 'date']

    def __str__(self):
        return f"{self.student.full_name} - {self.subject.name} - {self.date} - {self.status}"


class UploadedFile(models.Model):
    """Model for subject-wise file uploads."""
    FILE_TYPES = [
        ('notes', 'Notes'),
        ('assignment', 'Assignment'),
        ('question_paper', 'Question Paper'),
        ('syllabus', 'Syllabus'),
        ('other', 'Other'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='uploaded_files')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='uploaded_files')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to='students/files/')
    file_type = models.CharField(max_length=20, choices=FILE_TYPES, default='other')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.title} - {self.subject.name} - {self.student.full_name}"

