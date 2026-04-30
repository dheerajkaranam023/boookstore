from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from store.models import *
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required


def register(request):
    if request.method == 'POST':
        User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )
        return redirect('/login/')
    return render(request, 'register.html')


def user_login(request):
    if request.method == 'POST':
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('/welcome/')
    return render(request, 'login.html')


def welcome(request):
    return render(request, 'welcome.html')


def books(request):
    data = Book.objects.all()
    return render(request, 'books.html', {'books': data})


def get_cart(user):
    cart, created = Cart.objects.get_or_create(user=user)
    return cart


def add_to_cart(request, id):
    book = Book.objects.get(id=id)
    cart = get_cart(request.user)
    item, created = CartItem.objects.get_or_create(cart=cart, book=book)
    item.quantity += 1
    item.save()
    return redirect('/cart/')


def cart(request):
    cart = get_cart(request.user)
    items = CartItem.objects.filter(cart=cart)
    
    # Calculate subtotal for each item and the overall total
    total = 0
    for item in items:
        item.subtotal = item.book.price * item.quantity  # Creates subtotal for the table
        total += item.subtotal  # Adds to the grand total
    
    return render(request, 'cart.html', {'items': items, 'total': total})

def increase(request, id):
    item = CartItem.objects.get(id=id)
    item.quantity += 1
    item.save()
    return redirect('/cart/')


def decrease(request, id):
    item = CartItem.objects.get(id=id)
    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    return redirect('/cart/')


def remove(request, id):
    CartItem.objects.get(id=id).delete()
    return redirect('/cart/')


def place_order(request):
    cart = get_cart(request.user)
    items = CartItem.objects.filter(cart=cart)

    order = Order.objects.create(user=request.user)

    for i in items:
        OrderItem.objects.create(
            order=order,
            book=i.book,
            quantity=i.quantity
        )

    items.delete()
    return redirect('/orders/')


# Inside your CartItem model
@property
def subtotal(self):
    return self.book.price * self.quantity

@login_required
def orders(request):
    data = Order.objects.filter(user=request.user)
    return render(request, 'orders.html', {'orders': data})


def user_logout(request):
    logout(request)
    return redirect('/login/')

@login_required
def order_detail(request, id):
    order = get_object_or_404(Order, id=id, user=request.user)
    items = order.orderitem_set.all()

    return render(request, 'order_detail.html', {
        'order': order,
        'items': items
    })
    
def user_logout(request):
    logout(request)
    return redirect('/login/')
