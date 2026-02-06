from django.shortcuts import render, redirect
from django.http import HttpResponse
from reportlab.pdfgen import canvas
import openpyxl
from .models import Student, Course, Registration
from .forms import CourseForm  # ✅ for course form
import os
from django.conf import settings

# ------------------ Home & About ------------------
def home(request):
    return render(request, 'myapp/home.html')

def about(request):
    return render(request, 'myapp/about.html')

# ------------------ Students ------------------
def students_list(request):
    students = Student.objects.all().order_by('name')
    return render(request, 'myapp/students.html', {'students': students})

# ------------------ Registrations ------------------
def registrations_list(request):
    registrations = Registration.objects.select_related('student', 'course')
    return render(request, 'myapp/registrations.html', {'registrations': registrations})

# ------------------ Export PDF ------------------
def export_registrations_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="registrations.pdf"'

    p = canvas.Canvas(response)
    p.setFont("Helvetica-Bold", 16)
    p.drawString(200, 800, "Registration List")

    p.setFont("Helvetica-Bold", 12)
    p.drawString(50, 760, "Student")
    p.drawString(250, 760, "Course")
    p.drawString(450, 760, "Date Registered")

    y = 740
    for reg in Registration.objects.select_related('student', 'course').all():
        p.setFont("Helvetica", 12)
        p.drawString(50, y, reg.student.name)
        p.drawString(250, y, reg.course.name)
        p.drawString(450, y, reg.date_registered.strftime("%Y-%m-%d"))
        y -= 20
        if y < 50:
            p.showPage()
            y = 800

    p.showPage()
    p.save()
    return response

# ------------------ Export Excel ------------------
def export_registrations_excel(request):
    registrations = Registration.objects.select_related('student', 'course').order_by('student__name')

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Registrations"

    ws.append(["Student Name", "Email", "Matricule", "Course Name", "Date Registered"])

    for reg in registrations:
        ws.append([
            reg.student.name,
            reg.student.email,
            reg.student.matricule,
            reg.course.name,
            reg.date_registered.strftime("%Y-%m-%d %H:%M")
        ])

    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=registrations.xlsx'
    wb.save(response)
    return response

# ------------------ Show base.html code (optional) ------------------
def show_base_template(request):
    path = os.path.join(settings.BASE_DIR, "myapp/templates/myapp/base.html")
    with open(path, "r") as f:
        code = f.read()
    return HttpResponse(f"<pre>{code}</pre>")

# ------------------ Courses ------------------
def courses_list(request):
    courses = Course.objects.all().order_by('name')
    return render(request, 'myapp/courses_list.html', {'courses': courses})

def add_course(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('courses_list')  # ✅ redirect to courses list
    else:
        form = CourseForm()
    return render(request, 'myapp/add_course.html', {'form': form})

