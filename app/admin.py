from django.contrib import admin
from .models import Product, Category, Order, Comment
from import_export.admin import ImportExportActionModelAdmin



class ProductInlines(admin.StackedInline):
    model = Product
    extra = 2


@admin.register(Category)
class CategoryAdmin(ImportExportActionModelAdmin):
    list_display = ['id', 'title', 'count_products']
    list_filter = ['title', 'created_ad']

    inlines = [
        ProductInlines
    ]

    def count_products(self,obj):
        return obj.products.count()
    
    count_products.short_description = 'All products'




@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['my_order', 'name','price','category', 'is_stock']
    list_filter = ['category']
    search_fields = ['name']


    def is_stock(self,obj):
        return obj.stock > 0
    
    is_stock.boolen = True




@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['name','phone','quantity','product']
    list_filter = ['quantity',]



@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['name','message','rating']
    list_filter = ['rating',]