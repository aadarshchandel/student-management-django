from django.db import models


class Student(models.Model):
    COURSE_CHOICES = [
        ('BTECH-CSE', 'B.Tech CSE'),
        ('BTECH-IT', 'B.Tech IT'),
        ('BCA', 'BCA'),
        ('MCA', 'MCA'),
        ('BSC', 'B.Sc'),
        ('MBA', 'MBA'),
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    roll_number = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    course = models.CharField(max_length=20, choices=COURSE_CHOICES)
    date_of_birth = models.DateField()
    address = models.TextField(blank=True)
    admission_date = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['-admission_date', 'first_name']

    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return f"{self.roll_number} - {self.full_name()}"