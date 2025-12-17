from django.db import models

# Create your models here.

#CUSTOMER MODEL
class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)

    def _str_(self):
        return self.name
    

#SERVICE MODEL
class Service(models.Model):
    service_name = models.CharField(max_length=100)
    category = models.CharField(unique=True)
    base_price = models.DecimalField(max_digits=10, decimal_places=2)

    def _str_(self):
        return self.service_name
    
#BOOKING MODEL
class Booking(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Completed', 'Completed')
    ]
    customer = models.ForeignKey(Customer,on_delete= models.CASCADE)
    service = models.ForeignKey(Service,on_delete= models.CASCADE)
    booking_date = models.DateTimeField()
    status = models.CharField(max_length=10,choices=STATUS_CHOICES,default='Pending')

    def __str__(self):
        return f"{self.customer.name} - {self.service.service_name} ({self.status})"