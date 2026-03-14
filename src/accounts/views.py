from django.shortcuts import render
from django.contrib.auth.mixins  import LoginRequiredMixin
from django.http import HttpResponse 
from django.views.generic import TemplateView

# Create your views here.
class salesView(LoginRequiredMixin, TemplateView):
    template_name="analitics/sales.html"
    
    def dispatch(self, request, *args, **kwargs):
        user=self.request.user
        if not user.is_staff:
            return HttpResponse("No permitido", status=401)
        return super(salesView, self).dispatch(request, *args, **kwargs)
    
    def get_context_data(self, *args, **kwargs):

        return super(salesView, self).get_context_data(*args, **kwargs)
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin


# Vista existente
class salesView(LoginRequiredMixin, TemplateView):
    template_name = "analitics/sales.html"


# Productos simulados
PRODUCTS = [
    {"id": 1, "name": "Laptop", "price": 1200},
    {"id": 2, "name": "Mouse", "price": 25},
    {"id": 3, "name": "Keyboard", "price": 45},
]


# Mostrar productos
def product_list(request):
    cart = request.session.get("cart", [])
    return render(request, "sales/sales.html", {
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

    return render(request, "sales/cart.html", {
        "cart": cart,
        "total": total
    })


# Procesar pedido
def process_order(request):
    request.session["cart"] = []
    return HttpResponse("Order processed successfully 🎉")