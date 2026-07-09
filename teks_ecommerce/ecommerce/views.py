from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Product, Order, Transaction
from .forms import RegisterForm, ProductForm

# --- Customer Views ---
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'customer/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('customer_dashboard')
    return render(request, 'customer/login.html')

@login_required
def customer_dashboard(request):
    products = Product.objects.all()
    return render(request, 'customer/dashboard.html', {'products': products})

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))
    total_price = product.amount * quantity

    order = Order.objects.create(
        customer=request.user,
        product=product,
        quantity=quantity,
        total_price=total_price
    )

    # Pass the order to template
    return render(request, 'customer/add_to_cart.html', {'order': order})

@login_required
def payment_view(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    Transaction.objects.create(customer=request.user, product_name=order.product.name, amount=order.total_price)
    return render(request, 'customer/payment.html', {'order': order})

@login_required
def orders_view(request):
    orders = Order.objects.filter(customer=request.user)
    return render(request, 'customer/orders.html', {'orders': orders})

# --- Admin Views ---
@login_required
def admin_dashboard(request):
    return render(request, 'admin/dashboard.html')

@login_required
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        form = ProductForm()
    return render(request, 'admin/product_create.html', {'form': form})

@login_required
def product_update(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        form = ProductForm(instance=product)
    return render(request, 'admin/product_update.html', {'form': form})

@login_required
def transactions_view(request):
    transactions = Transaction.objects.all()
    return render(request, 'admin/transactions.html', {'transactions': transactions})

def logout_view(request):
    logout(request)
    return redirect('login')



def base(request):
    return render(request,'customer/base.html')


# views.py
@login_required
def cart_page(request):
    orders = Order.objects.filter(customer=request.user)
    return render(request, 'customer/carts.html', {'orders': orders})


@login_required
def buy_now(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    quantity = 1
    total_price = product.amount * quantity

    order = Order.objects.create(
        customer=request.user,
        product=product,
        quantity=quantity,
        total_price=total_price
    )
    return redirect('payment', order_id=order.id)
