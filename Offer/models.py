from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

class Reservation(models.Model):
    reservation_id = models.AutoField(primary_key=True)
    customer_name = models.CharField(max_length=30)
    contact_number = models.CharField(max_length=15)
    reservation_date = models.DateTimeField()
    number_of_guests = models.PositiveIntegerField()
    reservation_time = models.TimeField(default=timezone.now)

    def clean(self):
        super().clean()
        if self.reservation_date and self.reservation_date < timezone.now():
            raise ValidationError({ 
                'reservation_date': "Can't book a date in the past."
            })

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.customer_name
