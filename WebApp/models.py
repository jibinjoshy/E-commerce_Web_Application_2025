from django.db import models

# Create your models here.
class registerationDB(models.Model):
    Username=models.CharField(max_length=50,null=True,blank=True)
    Email=models.EmailField(max_length=150,null=True,blank=True)
    Password=models.CharField(max_length=50,null=True,blank=True)
    Confirm_Password=models.CharField(max_length=50,null=True,blank=True)
class cartDB(models.Model):
    Username=models.CharField(max_length=50,null=True,blank=True)
    ProductName=models.CharField(max_length=50,null=True,blank=True)
    Quantity=models.IntegerField(null=True,blank=True)
    Price=models.IntegerField(null=True,blank=True)
    Total_Price=models.IntegerField(null=True,blank=True)
    ProductImage=models.ImageField(upload_to="Cart Images",null=True,blank=True)
class contactDB(models.Model):
    Name=models.CharField(max_length=50,null=True,blank=True)
    Email=models.EmailField(max_length=150,null=True,blank=True)
    Subject=models.CharField(max_length=50,null=True,blank=True)
    Message=models.CharField(max_length=250,null=True,blank=True)
class checkoutDB(models.Model):
    Customer_Name=models.CharField(max_length=50,null=True,blank=True)
    Customer_Email=models.EmailField(max_length=150,null=True,blank=True)
    Customer_Place=models.CharField(max_length=50,null=True,blank=True)
    Customer_Address=models.CharField(max_length=200,null=True,blank=True)
    Customer_Pincode=models.IntegerField(null=True,blank=True)
    Customer_Phonenumber=models.IntegerField(null=True,blank=True)
    Total_Amount=models.IntegerField(null=True,blank=True)

