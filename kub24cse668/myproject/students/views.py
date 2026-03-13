from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy, reverse
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.utils import timezone
from datetime import datetime, timedelta
from .models import Student, Subject, Attendance, UploadedFile
from .forms import StudentForm, SubjectForm, AttendanceForm, AttendanceBulkForm, UploadedFileForm


# ============ Student Views ============

class StudentListView(ListView):
    """List all students sorted in ascending order."""
    model = Student
    template_name = 'students/student_list.html'
    context_object_name = 'students'
    paginate_by = 20

    def get_queryset(self):
        queryset = Student.objects.all()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search) |
                Q(roll_number__icontains=search) |
                Q(email__icontains=search)
            )
        return queryset


class StudentDetailView(DetailView):
    """Student detail view with attendance info."""
    model = Student
    template_name = 'students/student_detail.html'
    context_object_name = 'student'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        student = self.object
        context['attendance_by_subject'] = student.attendance_by_subject
        context['recent_attendances'] = student.attendances.all()[:10]
        context['uploaded_files'] = student.uploaded_files.all()[:5]
        return context


class StudentCreateView(CreateView):
    """Create new student."""
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('students:student_list')

    def form_valid(self, form):
        messages.success(self.request, 'Student added successfully!')
        return super().form_valid(form)


class StudentUpdateView(UpdateView):
    """Update student."""
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'

    def get_success_url(self):
        return reverse_lazy('students:student_detail', kwargs={'pk': self.object.pk})

    def form_valid(self, form):
        messages.success(self.request, 'Student updated successfully!')
        return super().form_valid(form)


class StudentDeleteView(DeleteView):
    """Delete student."""
    model = Student
    template_name = 'students/student_confirm_delete.html'
    success_url = reverse_lazy('students:student_list')

    def form_valid(self, form):
        messages.success(self.request, 'Student deleted successfully!')
        return super().form_valid(form)


# ============ Subject Views ============

class SubjectListView(ListView):
    """List all subjects."""
    model = Subject
    template_name = 'students/subject_list.html'
    context_object_name = 'subjects'


class SubjectCreateView(CreateView):
    """Create new subject."""
    model = Subject
    form_class = SubjectForm
    template_name = 'students/subject_form.html'
    success_url = reverse_lazy('students:subject_list')

    def form_valid(self, form):
        messages.success(self.request, 'Subject created successfully!')
        return super().form_valid(form)


class SubjectDetailView(DetailView):
    """Subject detail view with students and files."""
    model = Subject
    template_name = 'students/subject_detail.html'
    context_object_name = 'subject'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        subject = self.object
        context['students'] = subject.students.all()
        context['files'] = subject.uploaded_files.all()
        return context


# ============ Attendance Views ============

@login_required
def attendance_view(request):
    """Daily attendance marking view."""
    if request.method == 'POST':
        form = AttendanceBulkForm(request.POST)
        if form.is_valid():
            date = form.cleaned_data['date']
            subject = form.cleaned_data['subject']
            
            students = subject.students.all()
            
            for student in students:
                status = request.POST.get(f'status_{student.id}', 'absent')
                attendance, created = Attendance.objects.update_or_create(
                    student=student,
                    subject=subject,
                    date=date,
                    defaults={'status': status}
                )
            
            messages.success(request, f'Attendance marked for {date}')
            return redirect('students:attendance')
    else:
        form = AttendanceBulkForm()
    
    today = timezone.now().date()
    subjects = Subject.objects.all()
    
    context = {
        'form': form,
        'subjects': subjects,
        'today': today,
    }
    return render(request, 'students/attendance.html', context)


@login_required
def attendance_detail(request, student_id):
    """View attendance details for a student."""
    student = get_object_or_404(Student, id=student_id)
    attendances = student.attendances.all().order_by('-date')
    
    context = {
        'student': student,
        'attendances': attendances,
        'attendance_by_subject': student.attendance_by_subject,
        'attendance_percentage': student.attendance_percentage,
        'is_below_70_percent': student.is_below_70_percent,
    }
    return render(request, 'students/attendance_detail.html', context)


# ============ Student Dashboard ============

@login_required
def student_dashboard(request):
    """Main student dashboard with all information."""
    # Sort students by first_name in ascending order
    students = Student.objects.all().order_by('first_name', 'last_name')
    
    total_students = students.count()
    below_70_count = sum(1 for s in students if s.is_below_70_percent)
    above_70_count = total_students - below_70_count
    
    recent_attendances = Attendance.objects.all().order_by('-date')[:20]
    
    subjects = Subject.objects.all()
    
    uploaded_files = UploadedFile.objects.all().order_by('-uploaded_at')[:10]
    
    context = {
        'total_students': total_students,
        'below_70_count': below_70_count,
        'above_70_count': above_70_count,
        'students': students,
        'subjects': subjects,
        'recent_attendances': recent_attendances,
        'uploaded_files': uploaded_files,
    }
    return render(request, 'students/dashboard.html', context)


# ============ File Upload Views ============

@login_required
def upload_file(request):
    """Upload file for a subject."""
    if request.method == 'POST':
        form = UploadedFileForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'File uploaded successfully!')
            return redirect('students:upload_file')
    else:
        form = UploadedFileForm()
    
    files = UploadedFile.objects.all().order_by('-uploaded_at')[:20]
    
    context = {
        'form': form,
        'files': files,
    }
    return render(request, 'students/upload_file.html', context)


@login_required
def files_by_subject(request, subject_id):
    """View all files for a specific subject."""
    subject = get_object_or_404(Subject, id=subject_id)
    files = subject.uploaded_files.all()
    
    context = {
        'subject': subject,
        'files': files,
    }
    return render(request, 'students/files_by_subject.html', context)


@login_required
def my_files(request):
    """View files uploaded by current user."""
    files = UploadedFile.objects.all().order_by('-uploaded_at')
    
    context = {
        'files': files,
    }
    return render(request, 'students/my_files.html', context)


# ============ Reports ============

@login_required
def attendance_report(request):
    """Generate attendance report."""
    students = Student.objects.all()
    
    report_data = []
    for student in students:
        attendance_by_subject = student.attendance_by_subject
        report_data.append({
            'student': student,
            'overall_percentage': student.attendance_percentage,
            'is_below_70': student.is_below_70_percent,
            'subjects': attendance_by_subject,
        })
    
    context = {
        'report_data': report_data,
        'total_students': len(report_data),
        'below_70_count': sum(1 for r in report_data if r['is_below_70']),
    }
    return render(request, 'students/attendance_report.html', context)
