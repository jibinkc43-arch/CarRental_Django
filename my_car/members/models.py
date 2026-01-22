from django.db import models

class Register(models.Model):
    username = models.CharField(max_length=200, unique=True)  
    password = models.CharField(max_length=200)
    phonenumber = models.CharField(max_length=200)
    email = models.EmailField(max_length=200)

    def __str__(self):
        return self.username
    

class Car(models.Model):
    CATEGORY_CHOICES = [
        ('premium', 'Premium'),
        ('offroad', 'Offroad'),
    ]
    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='cars/')

    def __str__(self):
        return f"{self.brand} {self.name}"


# ----------------------------------------------------
# ✅ NEW BOOKING MODEL
# ----------------------------------------------------
class Booking(models.Model):
    user = models.ForeignKey(Register, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)

    from_date = models.DateField()
    to_date = models.DateField()

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=50)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking #{self.id} - {self.user.username} → {self.car.name}"
