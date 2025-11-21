from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category, Order, Comment
from django.http import JsonResponse
from .filter import filter_by
from .form import FormModelOrder, FormModelComment
from django.contrib import messages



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
    comments = product.comments.filter(is_handle=False)
    related_products = Product.objects.filter(
    category=product.category
).exclude(id=product.id).order_by('-created_ad')[:4]
    
    context = {
        'product' : product,
        'comments' : comments,
        'related_products' : related_products
    }
    return render(request,'app/detail.html',context)





def order(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = FormModelOrder(request.POST, request.FILES)
        
        if form.is_valid():
            order = form.save(commit=False)
            order.product = product
            order.save()
            # messages.success(request, 'Order successfully sent ✅')
            return redirect('app:detail', pk=product.id)


    else:
        form = FormModelOrder()

    context = {
        'form': form,
        'product': product
    }

    return render(request, 'app/detail.html', context)



def comment(request, product_id):
    product = get_object_or_404(Product, pk=product_id)

    if request.method == 'POST':
        form = FormModelComment(request.POST, request.FILES)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.product = product
            comment.save()

            return redirect('app:detail', product_id=product.id)

    else:
        form = FormModelComment()

    context = {
        'form': form,
        'product': product
    }

    return render(request, 'app/detail.html', context)
