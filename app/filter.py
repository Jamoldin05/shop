from .models import Product
from django.shortcuts import render
from django.db.models import Q



def filter_by(request,filter_type):

    products = Product.objects.all()
    if filter_type == 'expensive':
        products = products.order_by('-price')
    else :
        products = products.order_by('price')

    context = {
        'products' : products
    }

    return render(request, 'app/home.html', context)


def search(request):
    q = request.GET.get('q', '')
    if q:
        products = Product.objects.filter(
            Q(name__icontains = q) | Q(description__icontains = q)
        )
    else :
        products = Product.objects.all()

    context = {
        'products' : products,
        'q' : q
    }

    return render(request, 'app/home.html', context)