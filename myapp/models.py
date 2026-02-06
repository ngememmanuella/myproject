from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    matricule = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True, null=True) 



    def __str__(self):
        return self.name


class Registration(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    mark = models.FloatField(null=True, blank=True)  # 👈 ADD THIS LINE
    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.course} ({self.mark})"

