from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin


# Vista existente
class salesView(LoginRequiredMixin, TemplateView):
    template_name = "analytics/sales.html"


# Productos simulados
PRODUCTS = [
    {"id": 1, "name": "Laptop", "price": 1200},
    {"id": 2, "name": "Mouse", "price": 25},
    {"id": 3, "name": "Keyboard", "price": 45},
]


# Mostrar productos
def product_list(request):
    cart = request.session.get("cart", [])
    return render(request, "analytics/sales.html", {
        "products": PRODUCTS,
        "cart": cart
    })


# Agregar al carrito
def add_to_cart(request, product_id):
    cart = request.session.get("cart", [])

    for product in PRODUCTS:
        if product["id"] == product_id:
            cart.append(product)

    request.session["cart"] = cart
    return redirect("sales")


# Ver carrito
def show_cart(request):
    cart = request.session.get("cart", [])
    total = sum(p["price"] for p in cart)

    return render(request, "analytics/cart.html", {
        "cart": cart,
        "total": total
    })


# Procesar pedido
def process_order(request):
    request.session["cart"] = []
    return HttpResponse("Order processed successfully 🎉")