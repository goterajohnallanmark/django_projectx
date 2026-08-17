from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponse
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView
)
from django.urls import reverse_lazy
from django.contrib import messages
from django.utils import timezone
from datetime import datetime
from .models import (
    Customer, TableCategory, Table, ReservationStatus, 
    Reservation, Payment, AuditLog
)
from .forms import (
    CustomerForm, TableCategoryForm, TableForm, ReservationStatusForm,
    ReservationForm, PaymentForm, AuditLogForm
)


# ============ HOME VIEW ============
def home(request):
    return HttpResponse("Welcome to Django Table Reservation System")


# ============ CUSTOMER VIEWS ============

class CustomerListView(ListView):
    model = Customer
    template_name = 'customer_list.html'
    context_object_name = 'customers'
    paginate_by = 10


class CustomerDetailView(DetailView):
    model = Customer
    template_name = 'customer_detail.html'
    context_object_name = 'customer'


class CustomerCreateView(CreateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'customer_form.html'
    success_url = reverse_lazy('reservation_app:customer_list')

    def form_valid(self, form):
        messages.success(self.request, 'Customer created successfully.')
        return super().form_valid(form)


class CustomerUpdateView(UpdateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'customer_form.html'
    success_url = reverse_lazy('reservation_app:customer_list')

    def form_valid(self, form):
        messages.success(self.request, 'Customer updated successfully.')
        return super().form_valid(form)


class CustomerDeleteView(DeleteView):
    model = Customer
    template_name = 'customer_confirm_delete.html'
    success_url = reverse_lazy('reservation_app:customer_list')

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Customer deleted successfully.')
        return super().delete(request, *args, **kwargs)


# ============ TABLE CATEGORY VIEWS ============

class TableCategoryListView(ListView):
    model = TableCategory
    template_name = 'category_list.html'
    context_object_name = 'categories'
    paginate_by = 10


class TableCategoryDetailView(DetailView):
    model = TableCategory
    template_name = 'category_detail.html'
    context_object_name = 'category'


class TableCategoryCreateView(CreateView):
    model = TableCategory
    form_class = TableCategoryForm
    template_name = 'category_form.html'
    success_url = reverse_lazy('reservation_app:category_list')

    def form_valid(self, form):
        messages.success(self.request, 'Table category created successfully.')
        return super().form_valid(form)


class TableCategoryUpdateView(UpdateView):
    model = TableCategory
    form_class = TableCategoryForm
    template_name = 'category_form.html'
    success_url = reverse_lazy('reservation_app:category_list')

    def form_valid(self, form):
        messages.success(self.request, 'Table category updated successfully.')
        return super().form_valid(form)


class TableCategoryDeleteView(DeleteView):
    model = TableCategory
    template_name = 'category_confirm_delete.html'
    success_url = reverse_lazy('reservation_app:category_list')

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Table category deleted successfully.')
        return super().delete(request, *args, **kwargs)


# ============ TABLE VIEWS ============

class TableListView(ListView):
    model = Table
    template_name = 'table_list.html'
    context_object_name = 'tables'
    paginate_by = 10


class TableDetailView(DetailView):
    model = Table
    template_name = 'table_detail.html'
    context_object_name = 'table'


class TableCreateView(CreateView):
    model = Table
    form_class = TableForm
    template_name = 'table_form.html'
    success_url = reverse_lazy('reservation_app:table_list')

    def form_valid(self, form):
        messages.success(self.request, 'Table created successfully.')
        return super().form_valid(form)


class TableUpdateView(UpdateView):
    model = Table
    form_class = TableForm
    template_name = 'table_form.html'
    success_url = reverse_lazy('reservation_app:table_list')

    def form_valid(self, form):
        messages.success(self.request, 'Table updated successfully.')
        return super().form_valid(form)


class TableDeleteView(DeleteView):
    model = Table
    template_name = 'table_confirm_delete.html'
    success_url = reverse_lazy('reservation_app:table_list')

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Table deleted successfully.')
        return super().delete(request, *args, **kwargs)


# ============ RESERVATION STATUS VIEWS ============

class ReservationStatusListView(ListView):
    model = ReservationStatus
    template_name = 'status_list.html'
    context_object_name = 'statuses'
    paginate_by = 10


class ReservationStatusDetailView(DetailView):
    model = ReservationStatus
    template_name = 'status_detail.html'
    context_object_name = 'status'


class ReservationStatusCreateView(CreateView):
    model = ReservationStatus
    form_class = ReservationStatusForm
    template_name = 'status_form.html'
    success_url = reverse_lazy('reservation_app:status_list')

    def form_valid(self, form):
        messages.success(self.request, 'Reservation status created successfully.')
        return super().form_valid(form)


class ReservationStatusUpdateView(UpdateView):
    model = ReservationStatus
    form_class = ReservationStatusForm
    template_name = 'status_form.html'
    success_url = reverse_lazy('reservation_app:status_list')

    def form_valid(self, form):
        messages.success(self.request, 'Reservation status updated successfully.')
        return super().form_valid(form)


class ReservationStatusDeleteView(DeleteView):
    model = ReservationStatus
    template_name = 'status_confirm_delete.html'
    success_url = reverse_lazy('reservation_app:status_list')

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Reservation status deleted successfully.')
        return super().delete(request, *args, **kwargs)


# ============ RESERVATION VIEWS ============

class ReservationListView(ListView):
    model = Reservation
    template_name = 'reservation_list.html'
    context_object_name = 'reservations'
    paginate_by = 10

    def get_queryset(self):
        queryset = Reservation.objects.select_related('customer', 'table', 'status')
        
        # Filter by customer
        customer_id = self.request.GET.get('customer_id')
        if customer_id:
            queryset = queryset.filter(customer_id=customer_id)
        
        # Filter by reservation date
        res_date = self.request.GET.get('reservation_date')
        if res_date:
            queryset = queryset.filter(reservation_date=res_date)
        
        return queryset


class ReservationDetailView(DetailView):
    model = Reservation
    template_name = 'reservation_detail.html'
    context_object_name = 'reservation'


class ReservationCreateView(CreateView):
    model = Reservation
    form_class = ReservationForm
    template_name = 'reservation_form.html'
    success_url = reverse_lazy('reservation_app:reservation_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        # Create audit log for new reservation
        AuditLog.objects.create(
            reservation=self.object,
            action='CREATED',
            performed_by=self.request.user,
            action_time=timezone.now(),
            details='Reservation created'
        )
        messages.success(self.request, 'Reservation created successfully.')
        return response


class ReservationUpdateView(UpdateView):
    model = Reservation
    form_class = ReservationForm
    template_name = 'reservation_form.html'
    success_url = reverse_lazy('reservation_app:reservation_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        # Create audit log for update
        AuditLog.objects.create(
            reservation=self.object,
            action='UPDATED',
            performed_by=self.request.user,
            action_time=timezone.now(),
            details='Reservation updated'
        )
        messages.success(self.request, 'Reservation updated successfully.')
        return response


class ReservationDeleteView(DeleteView):
    model = Reservation
    template_name = 'reservation_confirm_delete.html'
    success_url = reverse_lazy('reservation_app:reservation_list')

    def delete(self, request, *args, **kwargs):
        obj = self.get_object()
        # Create audit log for cancellation
        AuditLog.objects.create(
            reservation=obj,
            action='CANCELLED',
            performed_by=request.user,
            action_time=timezone.now(),
            details='Reservation cancelled'
        )
        messages.success(request, 'Reservation cancelled successfully.')
        return super().delete(request, *args, **kwargs)


# ============ PAYMENT VIEWS ============

class PaymentListView(ListView):
    model = Payment
    template_name = 'payment_list.html'
    context_object_name = 'payments'
    paginate_by = 10

    def get_queryset(self):
        queryset = Payment.objects.select_related('reservation', 'reservation__customer')
        
        # Filter by reservation
        reservation_id = self.request.GET.get('reservation_id')
        if reservation_id:
            queryset = queryset.filter(reservation_id=reservation_id)
        
        return queryset


class PaymentDetailView(DetailView):
    model = Payment
    template_name = 'payment_detail.html'
    context_object_name = 'payment'


class PaymentCreateView(CreateView):
    model = Payment
    form_class = PaymentForm
    template_name = 'payment_form.html'
    success_url = reverse_lazy('reservation_app:payment_list')

    def form_valid(self, form):
        messages.success(self.request, 'Payment created successfully.')
        return super().form_valid(form)


class PaymentUpdateView(UpdateView):
    model = Payment
    form_class = PaymentForm
    template_name = 'payment_form.html'
    success_url = reverse_lazy('reservation_app:payment_list')

    def form_valid(self, form):
        messages.success(self.request, 'Payment updated successfully.')
        return super().form_valid(form)


# ============ AUDIT LOG VIEWS ============

class AuditLogListView(ListView):
    model = AuditLog
    template_name = 'auditlog_list.html'
    context_object_name = 'audit_logs'
    paginate_by = 20

    def get_queryset(self):
        queryset = AuditLog.objects.select_related('reservation', 'performed_by')
        
        # Filter by reservation
        reservation_id = self.request.GET.get('reservation_id')
        if reservation_id:
            queryset = queryset.filter(reservation_id=reservation_id)
        
        return queryset


class AuditLogDetailView(DetailView):
    model = AuditLog
    template_name = 'auditlog_detail.html'
    context_object_name = 'audit_log'
