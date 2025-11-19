from django import forms
from .models import Product


class FormModelProduct(forms.Modelform):
    class Meta:
        model = Product
        exclude = ()
    
