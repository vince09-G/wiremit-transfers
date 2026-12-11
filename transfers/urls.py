
from django.urls import path

from . import views

urlpatterns = [
    path('health/', views.health_check, name='health'),

    path('transfers/', views.create_transfer, name='create_transfer'),
    path('transfers/<int:transfer_id>/', views.get_transfer, name='get_transfer'),
    path('transfers/<int:transfer_id>/cancel/', views.cancel_transfer, name='cancel_transfer'),

    path('customers/<int:customer_id>/transfers/', views.customer_transfers, name='customer_transfers'),
]
