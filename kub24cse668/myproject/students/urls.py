from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    # Students
    path('students/', views.StudentListView.as_view(), name='student_list'),
    path('student/new/', views.StudentCreateView.as_view(), name='student_create'),
    path('student/<int:pk>/', views.StudentDetailView.as_view(), name='student_detail'),
    path('student/<int:pk>/edit/', views.StudentUpdateView.as_view(), name='student_update'),
    path('student/<int:pk>/delete/', views.StudentDeleteView.as_view(), name='student_delete'),
    
    # Subjects
    path('subjects/', views.SubjectListView.as_view(), name='subject_list'),
    path('subject/new/', views.SubjectCreateView.as_view(), name='subject_create'),
    path('subject/<int:pk>/', views.SubjectDetailView.as_view(), name='subject_detail'),
    
    # Attendance
    path('attendance/', views.attendance_view, name='attendance'),
    path('attendance/<int:student_id>/', views.attendance_detail, name='attendance_detail'),
    path('attendance/report/', views.attendance_report, name='attendance_report'),
    
    # Dashboard
    path('dashboard/', views.student_dashboard, name='dashboard'),
    
    # File Uploads
    path('upload/', views.upload_file, name='upload_file'),
    path('files/', views.my_files, name='my_files'),
    path('files/subject/<int:subject_id>/', views.files_by_subject, name='files_by_subject'),
]
