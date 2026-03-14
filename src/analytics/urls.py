
from django.urls import path
from . import views

urlpatterns = [
    path("sales/", views.product_list, name="sales"),
    path("add/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("cart/", views.show_cart, name="show_cart"),
    path("process/", views.process_order, name="process_order"),
]