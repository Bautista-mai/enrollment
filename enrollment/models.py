from django.db import models

class Student(models.Model):

    student_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50)
    gender = models.CharField(max_length=10, choices=[('Male', 'Male'), ('Female', 'Female')])
    birth_date = models.DateField()
    address = models.CharField(max_length=200)
    contact_number = models.CharField(max_length=20)
    email = models.EmailField()

  
    guardian_name = models.CharField(max_length=100)
    guardian_contact = models.CharField(max_length=20)
    previous_school = models.CharField(max_length=150, blank=True)


    course = models.CharField(max_length=100)
    year_level = models.PositiveSmallIntegerField()
    section = models.CharField(max_length=20)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.last_name}, {self.first_name}"