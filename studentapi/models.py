from django.db import models


# Create your models here.
class Student(models.Model):
    student_id = models.CharField(max_length=13, primary_key=True)
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    year_level = models.CharField(max_length=100)


    def __str__(self):
        return f"{self.full_name} - {self.course} (Year {self.year_level})"