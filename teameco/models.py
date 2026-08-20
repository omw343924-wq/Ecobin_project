from django.db import models
from django.core.validators import RegexValidator

# Create your models here.

# class loginpage(models.Model):
#     email=models.EmailField()
#     password=models.IntegerField()
    # role=models.CharField(max_length=100,blank=True,null=True)

# class adminseller(models.Model):
#     email=models.EmailField()
#     role=models.CharField(max_length=100,blank=True,null=True)

password_validator = RegexValidator(
    # Require at least one uppercase, one lowercase, one digit and one non-alphanumeric (special) character.
    # Allow any special character (not limited to a small set).
    regex=r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[^A-Za-z0-9]).{8,}$',
    message='Password must contain at least 8 characters, one uppercase letter, one lowercase letter, one number, and one special character.'
)

class adminlogin(models.Model):
    email=models.EmailField()
    # max_length raised so passwords longer than 8 chars are allowed
    password=models.CharField(max_length=128, validators=[password_validator])
    role=models.CharField(max_length=100,blank=True,null=True)

class adminsignin(models.Model):



    fullname=models.CharField(max_length=1400,blank=True,null=True)
    email=models.EmailField()
    # Add max_length for CharField and reuse the validator
    password=models.CharField(max_length=128, validators=[password_validator])
    address=models.CharField(max_length=100,blank=True,null=True)
    city=models.CharField(max_length=100,blank=True,null=True)
    state=models.CharField(max_length=100,blank=True,null=True)
    role=models.CharField(max_length=100,blank=True,null=True)

class myinventory(models.Model):
    centername=models.CharField(max_length=150,blank=True,null=True)
    category=models.CharField(max_length=150)
    quantity=models.IntegerField()
    weight=models.IntegerField()
    condition=models.CharField(max_length=100,blank=True,null=True)
    description=models.CharField(max_length=100,blank=True,null=True)

class choosecenter(models.Model):
    centername=models.CharField(max_length=150)
    address=models.CharField(max_length=150)
    wastetype=models.CharField(max_length=150)
    weight=models.IntegerField()
    number=models.IntegerField()

class collectoraddress(models.Model):
    shopname=models.CharField(max_length=150)
    ownername=models.CharField(max_length=150)
    number=models.IntegerField()
    address=models.CharField(max_length=100)
    openingtime=models.TimeField()
    closeingtime=models.TimeField()
    services=models.CharField(max_length=100)
    description=models.CharField(max_length=1000)

class contactus(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    number=models.IntegerField()
    subject=models.CharField(max_length=100)
    msg=models.CharField(max_length=10000)

# class Register(models.Model):
#     firstname = models.CharField(max_length=100)
#     lastname = models.CharField(max_length=100)
#     email = models.EmailField(unique=True)
#     password = models.CharField(max_length=100)
#     phone = models.CharField(max_length=15, blank=True)
#     dob = models.DateField(null=True, blank=True)
#     gender = models.CharField(max_length=20, blank=True)
#     address = models.CharField(max_length=255, blank=True)
#     city = models.CharField(max_length=100, blank=True)
#     state = models.CharField(max_length=100, blank=True)
#     role = models.CharField(max_length=50, blank=True)