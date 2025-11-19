
from django.shortcuts import render
from .models import Product, Category
from django.http import JsonResponse
from .filter import filter_by



def home(request,category_id = None):
    categories = Category.objects.all()
    
    if category_id:
        products = Product.objects.filter(category = category_id)
    else:
        products = Product.objects.all()
    
    context = {
        'categories':categories,
        'products':products
    }

    filter_by
    
    return render(request,'app/home.html',context)



def detail(request,product_id):
    product = Product.objects.get(id = product_id)
    if not product_id:
        return JsonResponse(data={'massage': 'Ooops page not found (:','status_code':404})
    context = {
        'product' : product
    }
    return render(request,'app/detail.html',context)