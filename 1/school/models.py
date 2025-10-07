from django.db import models
from django.urls import reverse

class Teacher(models.Model):
    name = models.CharField(max_length=200)
    subject = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name

class Student(models.Model):
    name = models.CharField(max_length=200)
    age = models.PositiveIntegerField(null=True, blank=True)
    # Changed from ForeignKey(Teacher) to ManyToManyField(Teacher)
    teachers = models.ManyToManyField(Teacher, related_name='students', blank=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('school:student_detail', args=[str(self.pk)])
