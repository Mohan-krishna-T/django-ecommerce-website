from django.shortcuts import render, get_object_or_404, redirect
from .models import Products


def home(request):
    search = request.GET.get('search', '')

    if search:
        products = Products.objects.filter(name__icontains=search)
    else:
        products = Products.objects.all()

    return render(request, 'store/home.html', {
        'products': products
    })


def product_detail(request, product_id):
    product = get_object_or_404(Products, id=product_id)

    return render(request, 'store/product_detail.html', {
        'product': product
    })


def add_to_cart(request, product_id):
    get_object_or_404(Products, id=product_id)

    cart_items = request.session.get('cart', {})
    product_id = str(product_id)

    cart_items[product_id] = cart_items.get(product_id, 0) + 1
    request.session['cart'] = cart_items

    return redirect('cart')


def cart(request):
    cart_data = request.session.get('cart', {})
    items = []
    total = 0

    for product_id, quantity in cart_data.items():
        product = get_object_or_404(Products, id=int(product_id))
        subtotal = product.price * quantity
        total += subtotal

        items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(request, 'store/cart.html', {
        'cart_items': items,
        'total': total
    })


def increase_quantity(request, product_id):
    cart_items = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart_items:
        cart_items[product_id] += 1

    request.session['cart'] = cart_items
    return redirect('cart')


def decrease_quantity(request, product_id):
    cart_items = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart_items:
        cart_items[product_id] -= 1

        if cart_items[product_id] <= 0:
            del cart_items[product_id]

    request.session['cart'] = cart_items
    return redirect('cart')


def remove_from_cart(request, product_id):
    cart_items = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart_items:
        del cart_items[product_id]

    request.session['cart'] = cart_items
    return redirect('cart')