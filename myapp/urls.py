from django.urls import path
from .views import (
    home,
    about,
    students_list,
    registrations_list,
    courses_list,
    add_course,
    export_registrations_excel,
    export_registrations_pdf,
)

urlpatterns = [
    # Home & About
    path('', home, name='home'),
    path('about/', about, name='about'),

    # Students
    path('students/', students_list, name='students_list'),

    # Courses
    path('courses/', courses_list, name='courses_list'),
    path('courses/add/', add_course, name='add_course'),

    # Registrations
    path('registrations/', registrations_list, name='registrations'),

    # Export
    path('export/registrations/', export_registrations_excel, name='export_registrations_excel'),
    path('export/registrations/pdf/', export_registrations_pdf, name='export_registrations_pdf'),
]

