from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings


class EmployeeUser(AbstractUser):
    employee_number = models.CharField(max_length=20, unique=True)
    phone_number = models.CharField(max_length=15, blank=True)
    tax_county = models.CharField(max_length=50)
    tax_state = models.CharField(max_length=2)
    tax_withholding = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0.0
    )
    k401_contribution = models.DecimalField( 
        max_digits=5,
        decimal_places=2,
        default=0.0   # percent (e.g., 6.00 for 6%)
    )
    is_manager = models.BooleanField(default=False)

    totp_secret = models.CharField(max_length=32, blank=True, null=True)
    mfa_enabled = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.get_full_name()} ({self.employee_number})"


class Car(models.Model):
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('pending', 'Pending Approval'),
        ('sold', 'Sold'),
    ]

    stock_number = models.CharField(max_length=20, unique=True)
    vin = models.CharField(max_length=17, unique=True)
    make = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    year = models.IntegerField()
    color = models.CharField(max_length=30)
    trim = models.CharField(max_length=30)
    condition = models.CharField(max_length=30)
    cost_price = models.DecimalField(max_digits=10, decimal_places=2)
    sale_price = models.DecimalField(max_digits=10, decimal_places=2)

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='available',
    )

    def __str__(self):
        return f"{self.year} {self.make} {self.model} | Stock #{self.stock_number}"


class SaleReport(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('denied', 'Denied'),
    ]

    date_sold = models.DateField()
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    employee = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    sale_price = models.DecimalField(max_digits=10, decimal_places=2)
    withholding = models.DecimalField(max_digits=7, decimal_places=2)
    payout = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')

    
    manager_note = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Sale: {self.car.stock_number} | {self.employee} | {self.date_sold} | {self.status}"
