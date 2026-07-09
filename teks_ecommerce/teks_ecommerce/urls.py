"""
URL configuration for teks_ecommerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from ecommerce import views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
        path('register/', views.register_view, name='register'),
    path('', views.login_view, name='login'),
    path('dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('payment/<int:order_id>/', views.payment_view, name='payment'),
    path('orders/', views.orders_view, name='orders'),
    path('base',views.base,name="base"),
    path('cart/', views.cart_page, name='cart_page'),
    path('buy_now/<int:product_id>/', views.buy_now, name='buy_now'),


    # Admin
    path('ecommerce/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('ecommerce/product/create/', views.product_create, name='product_create'),
    path('ecommerce/product/update/<int:product_id>/', views.product_update, name='product_update'),
    path('ecommerce/transactions/', views.transactions_view, name='transactions'),
    path('logout/', views.logout_view, name='logout'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
