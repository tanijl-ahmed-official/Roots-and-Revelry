from django.db import models

class Order(models.Model):
    PRODUCT_CHOICES = [
        ('Onigiri', 'Onigiri - $10.99'),
        ('Spring Rolls', 'Spring Rolls - $15.99'),
        ('chicken Rolls', 'Chicken Rolls - $19.99'),
        ('Ramen Bowl', 'Ramen Bowl - $14.50'),
        ('Tempura Shrimp', 'Tempura Shrimp - $16.00'),
    ]

    order_id = models.AutoField(primary_key=True)
    customer_name = models.CharField(max_length=50)
    adress = models.CharField(max_length=200)
    contact_number = models.CharField(max_length=15)
    product_name = models.CharField(max_length=100, choices=PRODUCT_CHOICES, default='chicken Rolls')
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    order_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer_name} - {self.product_name}"


class ReturnOrder(models.Model):
    return_id = models.AutoField(primary_key=True)
    order_id = models.ForeignKey(Order, on_delete=models.DO_NOTHING)
    reason = models.TextField()
    return_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.order_id
    
