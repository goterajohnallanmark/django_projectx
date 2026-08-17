from django.contrib import admin
from django.utils import timezone
from .models import (
    Customer, TableCategory, Table, ReservationStatus,
    Reservation, Payment, AuditLog
)


# ============ CUSTOMER Admin ============
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'email', 'phone', 'created_at']
    list_filter = ['created_at']
    search_fields = ['first_name', 'last_name', 'email', 'phone']
    ordering = ['last_name', 'first_name']


# ============ TABLE CATEGORY Admin ============
@admin.register(TableCategory)
class TableCategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name']
    ordering = ['name']


# ============ TABLE Admin ============
@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ['id', 'table_number', 'capacity', 'category', 'location', 'is_active', 'created_at']
    list_filter = ['is_active', 'category', 'created_at']
    search_fields = ['table_number', 'location']
    ordering = ['table_number']


# ============ RESERVATION STATUS Admin ============
@admin.register(ReservationStatus)
class ReservationStatusAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name']
    ordering = ['name']


# ============ RESERVATION Admin ============
@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'table', 'reservation_date', 'start_time', 'end_time', 'guests', 'status', 'created_at']
    list_filter = ['reservation_date', 'status', 'created_at']
    search_fields = ['customer__first_name', 'customer__last_name', 'table__table_number']
    ordering = ['-reservation_date', 'start_time']
    date_hierarchy = 'reservation_date'
    
    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        # Create audit log when reservation is created or updated in admin
        if change:
            action = 'UPDATED'
            details = 'Reservation updated via admin'
        else:
            action = 'CREATED'
            details = 'Reservation created via admin'
        
        AuditLog.objects.create(
            reservation=obj,
            action=action,
            performed_by=request.user,
            action_time=timezone.now(),
            details=details
        )
    
    def delete_model(self, request, obj):
        # Create audit log when reservation is deleted in admin
        AuditLog.objects.create(
            reservation=obj,
            action='DELETED',
            performed_by=request.user,
            action_time=timezone.now(),
            details='Reservation deleted via admin'
        )
        super().delete_model(request, obj)


# ============ PAYMENT Admin ============
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['id', 'reservation', 'amount', 'payment_method', 'payment_status', 'paid_at', 'created_at']
    list_filter = ['payment_status', 'payment_method', 'created_at']
    search_fields = ['reservation__id', 'transaction_ref']
    ordering = ['-created_at']
    readonly_fields = ['created_at', 'updated_at']


# ============ AUDIT LOG Admin ============
@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ['id', 'reservation', 'action', 'performed_by', 'action_time']
    list_filter = ['action', 'action_time']
    search_fields = ['reservation__id', 'performed_by__username']
    ordering = ['-action_time']
    readonly_fields = ['id', 'reservation', 'action', 'performed_by', 'action_time', 'details']
    
    # Disable manual addition and deletion
    def has_add_permission(self, request):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False
