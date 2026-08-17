from django.conf import settings
from django.db import models


# Customer model
class Customer(models.Model):
    id = models.BigAutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# Table Category model
class TableCategory(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


# Table model
class Table(models.Model):
    id = models.BigAutoField(primary_key=True)
    table_number = models.CharField(max_length=50, unique=True)
    capacity = models.PositiveIntegerField()
    location = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    category = models.ForeignKey(
        TableCategory,
        on_delete=models.PROTECT,
        related_name='tables'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['table_number']

    def __str__(self):
        return f"Table {self.table_number}"


# Reservation Status model
class ReservationStatus(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


# Reservation model
class Reservation(models.Model):
    id = models.BigAutoField(primary_key=True)
    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name='reservations'
    )
    table = models.ForeignKey(
        Table,
        on_delete=models.PROTECT,
        related_name='reservations'
    )
    reservation_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    guests = models.PositiveIntegerField()
    status = models.ForeignKey(
        ReservationStatus,
        on_delete=models.PROTECT,
        related_name='reservations'
    )
    notes = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-reservation_date', 'start_time']

    def __str__(self):
        return (
            f"{self.customer} - Table {self.table.table_number} "
            f"({self.reservation_date})"
        )


# Payment model
class Payment(models.Model):
    id = models.BigAutoField(primary_key=True)
    reservation = models.OneToOneField(
        Reservation,
        on_delete=models.PROTECT,
        related_name='payment'
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    payment_method = models.CharField(max_length=50)
    payment_status = models.CharField(
        max_length=20,
        choices=[
            ('PENDING', 'Pending'),
            ('PAID', 'Paid'),
            ('FAILED', 'Failed'),
            ('REFUNDED', 'Refunded'),
        ]
    )
    paid_at = models.DateTimeField(null=True, blank=True)
    transaction_ref = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Payment for Reservation #{self.reservation.id}"


# Audit Log model
class AuditLog(models.Model):
    id = models.BigAutoField(primary_key=True)
    reservation = models.ForeignKey(
        Reservation,
        on_delete=models.CASCADE,
        related_name='audit_logs'
    )
    action = models.CharField(max_length=100)
    performed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='reservation_audit_logs'
    )
    action_time = models.DateTimeField()
    details = models.TextField(null=True, blank=True)

    class Meta:
        ordering = ['-action_time']

    def __str__(self):
        return f"{self.action} - Reservation #{self.reservation.id}"