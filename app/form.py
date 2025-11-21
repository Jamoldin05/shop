from django import forms
from .models import Product, Order, Comment


class FormModelProduct(forms.ModelForm):
    class Meta:
        model = Product
        exclude = ()
    



class FormModelOrder(forms.ModelForm):
    class Meta:
        model = Order
        exclude = ('product',)



class FormModelComment(forms.ModelForm):
    class Meta:
        model = Comment 
        exclude = ('product',)