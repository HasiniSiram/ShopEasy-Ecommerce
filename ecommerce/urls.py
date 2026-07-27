from django.contrib import admin
from django.urls import path

from products.views import (
    home,
    product_detail,
    cart,
    checkout,
    register,
    user_login,
    user_logout
)

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),

    # Home
    path("", home, name="home"),

    # Product Details
    path("product/<int:id>/", product_detail, name="product_detail"),

    # Cart
    path("cart/", cart, name="cart"),

    # Checkout
    path("checkout/", checkout, name="checkout"),

    # Authentication
    path("register/", register, name="register"),
    path("login/", user_login, name="login"),
    path("logout/", user_logout, name="logout"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)