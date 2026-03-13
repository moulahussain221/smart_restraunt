from django.contrib import admin
from .models import Student, Subject, Attendance, UploadedFile


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['roll_number', 'first_name', 'last_name', 'email', 'phone', 'created_at']
    list_filter = ['gender', 'created_at']
    search_fields = ['first_name', 'last_name', 'roll_number', 'email']
    list_editable = ['first_name', 'last_name', 'email', 'phone']
    filter_horizontal = ['subjects']


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'created_at']
    search_fields = ['name', 'code']


class AttendanceInline(admin.TabularInline):
    model = Attendance
    extra = 0
    readonly_fields = ['date']


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'subject', 'date', 'status']
    list_filter = ['status', 'date', 'subject']
    search_fields = ['student__first_name', 'student__last_name', 'student__roll_number']
    list_editable = ['status']


@admin.register(UploadedFile)
class UploadedFileAdmin(admin.ModelAdmin):
    list_display = ['title', 'student', 'subject', 'file_type', 'uploaded_at']
    list_filter = ['file_type', 'subject', 'uploaded_at']
    search_fields = ['title', 'student__first_name', 'student__last_name']
    readonly_fields = ['uploaded_at']
