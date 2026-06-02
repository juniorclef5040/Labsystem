

# Create your models here.

from django.db import models



class Doctor(models.Model):
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    email = models.EmailField(max_length=254)
    specialization = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    status = models.CharField(max_length=20)
    def __str__(self):
        return f"{self.firstname} {self.lastname} - {self.specialization}"
    
class Scan(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    status = models.CharField(max_length=50)
    technician = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.technician}"
    
class Patient(models.Model):
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    history = models.TextField()
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.name

class Staff(models.Model):
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    phone = models.CharField(max_length=20)
    email = models.EmailField(max_length=254)
    department = models.CharField(max_length=100)
    address = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class User(models.Model):
    staffid = models.IntegerField()
    name = models.CharField(max_length=100)
    status = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    
class Report(models.Model):
    type = models.CharField(max_length=100)
    status = models.CharField(max_length=50)
    startdate = models.DateField()
    enddate = models.DateField()

    def __str__(self):
        return f"{self.type} ({self.startdate})"
    
class Consultant(models.Model):
   PatientCode = models.IntegerField()
   history = models.TextField()
   suggestion = models.TextField()
   doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
   treatment = models.TextField()
   status = models.CharField(max_length=50)
   appointmentdate = models.DateField()
   totalcost = models.IntegerField()

   def __str__(self):
        return "Consultation {self.PatientCode}"