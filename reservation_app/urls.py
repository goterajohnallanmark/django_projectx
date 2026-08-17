from django.urls import path
from .views import (
    home,
    
    # Customer
    CustomerListView, CustomerDetailView, CustomerCreateView,
    CustomerUpdateView, CustomerDeleteView,
    
    # Table Category
    TableCategoryListView, TableCategoryDetailView, TableCategoryCreateView,
    TableCategoryUpdateView, TableCategoryDeleteView,
    
    # Table
    TableListView, TableDetailView, TableCreateView,
    TableUpdateView, TableDeleteView,
    
    # Reservation Status
    ReservationStatusListView, ReservationStatusDetailView, 
    ReservationStatusCreateView, ReservationStatusUpdateView,
    ReservationStatusDeleteView,
    
    # Reservation
    ReservationListView, ReservationDetailView, ReservationCreateView,
    ReservationUpdateView, ReservationDeleteView,
    
    # Payment
    PaymentListView, PaymentDetailView, PaymentCreateView,
    PaymentUpdateView,
    
    # Audit Log
    AuditLogListView, AuditLogDetailView,
)

app_name = 'reservation_app'

urlpatterns = [
    # ============ HOME ============
    path('', home, name='home'),
    
    # ============ CUSTOMER URLs ============
    path('customers/', CustomerListView.as_view(), name='customer_list'),
    path('customers/add/', CustomerCreateView.as_view(), name='customer_create'),
    path('customers/<int:pk>/', CustomerDetailView.as_view(), name='customer_detail'),
    path('customers/<int:pk>/edit/', CustomerUpdateView.as_view(), name='customer_update'),
    path('customers/<int:pk>/delete/', CustomerDeleteView.as_view(), name='customer_delete'),

    # ============ TABLE CATEGORY URLs ============
    path('table-categories/', TableCategoryListView.as_view(), name='category_list'),
    path('table-categories/add/', TableCategoryCreateView.as_view(), name='category_create'),
    path('table-categories/<int:pk>/', TableCategoryDetailView.as_view(), name='category_detail'),
    path('table-categories/<int:pk>/edit/', TableCategoryUpdateView.as_view(), name='category_update'),
    path('table-categories/<int:pk>/delete/', TableCategoryDeleteView.as_view(), name='category_delete'),

    # ============ TABLE URLs ============
    path('tables/', TableListView.as_view(), name='table_list'),
    path('tables/add/', TableCreateView.as_view(), name='table_create'),
    path('tables/<int:pk>/', TableDetailView.as_view(), name='table_detail'),
    path('tables/<int:pk>/edit/', TableUpdateView.as_view(), name='table_update'),
    path('tables/<int:pk>/delete/', TableDeleteView.as_view(), name='table_delete'),

    # ============ RESERVATION STATUS URLs ============
    path('reservation-statuses/', ReservationStatusListView.as_view(), name='status_list'),
    path('reservation-statuses/add/', ReservationStatusCreateView.as_view(), name='status_create'),
    path('reservation-statuses/<int:pk>/', ReservationStatusDetailView.as_view(), name='status_detail'),
    path('reservation-statuses/<int:pk>/edit/', ReservationStatusUpdateView.as_view(), name='status_update'),
    path('reservation-statuses/<int:pk>/delete/', ReservationStatusDeleteView.as_view(), name='status_delete'),

    # ============ RESERVATION URLs ============
    path('reservations/', ReservationListView.as_view(), name='reservation_list'),
    path('reservations/add/', ReservationCreateView.as_view(), name='reservation_create'),
    path('reservations/<int:pk>/', ReservationDetailView.as_view(), name='reservation_detail'),
    path('reservations/<int:pk>/edit/', ReservationUpdateView.as_view(), name='reservation_update'),
    path('reservations/<int:pk>/cancel/', ReservationDeleteView.as_view(), name='reservation_delete'),

    # ============ PAYMENT URLs ============
    path('payments/', PaymentListView.as_view(), name='payment_list'),
    path('payments/add/', PaymentCreateView.as_view(), name='payment_create'),
    path('payments/<int:pk>/', PaymentDetailView.as_view(), name='payment_detail'),
    path('payments/<int:pk>/edit/', PaymentUpdateView.as_view(), name='payment_update'),

    # ============ AUDIT LOG URLs ============
    path('audit-logs/', AuditLogListView.as_view(), name='auditlog_list'),
    path('audit-logs/<int:pk>/', AuditLogDetailView.as_view(), name='auditlog_detail'),
]
