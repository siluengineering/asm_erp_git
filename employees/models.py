from django.db import models
from django.conf import settings

class PersonnelDetail(models.Model):
    employee = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='personnel')
    date_of_birth = models.DateField()
    address = models.TextField()
    contact_number = models.CharField(max_length=15)
    blood_group = models.CharField(max_length=5)

class FamilyDetail(models.Model):
    employee = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='family')
    member_name = models.CharField(max_length=100)
    relationship = models.CharField(max_length=50) # Spouse, Son, Daughter, etc.
    age = models.IntegerField()

    def __str__(self):
        return f"{self.member_name} ({self.relationship})"

class Qualification(models.Model):
    employee = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='qualifications')
    degree_name = models.CharField(max_length=100)
    institution = models.CharField(max_length=200)
    year_of_passing = models.IntegerField()