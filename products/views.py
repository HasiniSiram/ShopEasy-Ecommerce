from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Order

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

import json


# Home Page
def home(request):
    query = request.GET.get("q")

    if query:
        products = Product.objects.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )
    else:
        products = Product.objects.all()

    return render(request, "index.html", {
        "products": products
    })


# Product Detail Page
def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, "product_detail.html", {"product": product})


# Cart Page
def cart(request):
    return render(request, "cart.html")


# Checkout Page
@login_required(login_url="/login/")
def checkout(request):

    if request.method == "POST":

        customer_name = request.POST["name"]
        email = request.POST["email"]
        phone = request.POST["phone"]
        address = request.POST["address"]

        cart_data = request.POST["cart_data"]

        cart = json.loads(cart_data)

        for item in cart:

            product = Product.objects.get(id=item["id"])

            Order.objects.create(
                user=request.user,
                product=product,
                quantity=1,
                total_price=item["price"],
                customer_name=customer_name,
                email=email,
                phone=phone,
                address=address
            )

        return render(request, "success.html")

    return render(request, "checkout.html")


# Register
def register(request):

    if request.method == "POST":

        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return render(request, "register.html")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return render(request, "register.html")

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Registration successful. Please login.")
        return redirect("/login/")

    return render(request, "register.html")


# Login
def user_login(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("/")

        else:
            messages.error(request, "Invalid username or password.")

    return render(request, "login.html")


# Logout
def user_logout(request):

    logout(request)

    return redirect("/login/")