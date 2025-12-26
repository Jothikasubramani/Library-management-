from django.db import models
from django.utils import timezone
from datetime import date, timedelta

class Book(models.Model):
    book_name = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    published_year = models.IntegerField()
    status = models.CharField(max_length=20, default="Available")

    def __str__(self):
        return self.book_name


class Rent(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=200)
    customer_phone = models.CharField(max_length=20)
    rent_date = models.DateField(default=date.today)
    due_date = models.DateField(blank=True)
    return_date = models.DateField(null=True, blank=True)
    daily_rate = models.IntegerField(default=2)      # ₹2/day
    penalty_rate = models.IntegerField(default=10)   # ₹10/day late
    created_at = models.DateTimeField(default=timezone.now)

    def save(self, *args, **kwargs):
        if not self.due_date:
            self.due_date = self.rent_date + timedelta(days=7)
        super().save(*args, **kwargs)

    def total_cost(self):
        days = max(1, (self.due_date - self.rent_date).days)
        return days * self.daily_rate

    def return_amount(self):
        if not self.return_date:
            return self.total_cost()
        used_days = max(1, (self.return_date - self.rent_date).days)
        base_cost = used_days * self.daily_rate
        late_days = max(0, (self.return_date - self.due_date).days)
        penalty = late_days * self.penalty_rate
        return base_cost + penalty

    def __str__(self):
        return f"{self.book.book_name} - {self.customer_name}"
