from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=30)
    iu_number = models.IntegerField()
    branch = models.CharField(max_length=10)
    section = models.CharField(max_length=2)
    enrolled_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return f"Name:- {self.name} IU Number:- ({self.iu_number})"