
from django.db import models
from decimal import Decimal



class Datebase(models.Model):
    created_ad = models.DateTimeField(auto_now_add=True)
    update_ad = models.DateTimeField(auto_now =True)

    class Meta:
        abstract = True




class Category(Datebase):
    title = models.CharField(max_length=255,null=True, blank=True) 

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name_plural = 'categories'





class Product(Datebase):
    name = models.CharField(max_length=255,null = True,  blank= True)
    price = models.DecimalField(max_digits=14,decimal_places=2)
    description = models.TextField(null=True,blank=True)
    image = models.ImageField(upload_to='products/',null=True,blank=True)
    stock = models.PositiveSmallIntegerField(default=1)
    discount = models.PositiveSmallIntegerField(default=0)
    category = models.ForeignKey(Category,on_delete=models.SET_NULL,related_name='products',null=True,blank=True)    
    my_order = models.PositiveSmallIntegerField(default=0, blank=False,null=False)
    
    class Meta:
        ordering = ['my_order']
        
        
    def __str__(self):
        return self.name

    @property
    def discount_price(self):
        if self.discount:
            return self.price * Decimal(f"{1 - self.discount / 100}")
        return self.price
    




class Order(Datebase):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=30)
    quantity = models.PositiveIntegerField(default=1)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    
    
    def __str__(self):
        return f'{self.name} : {self.phone}'
    





class Comment(Datebase):
    class RatingChoices(models.IntegerChoices):
        ONE = 1, "⭐ 1"
        TWO = 2, "⭐⭐ 2"
        THREE = 3, "⭐⭐⭐ 3"
        FOUR = 4, "⭐⭐⭐⭐ 4"
        FIVE = 5, "⭐⭐⭐⭐⭐ 5"
    
    name = models.CharField(max_length=255)
    email = models.EmailField()
    message = models.TextField()
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name='comments')
    image = models.ImageField(upload_to='comments/%Y/%m/%d/',null=True,blank=True)
    rating = models.PositiveSmallIntegerField(choices=RatingChoices.choices,default = RatingChoices.FIVE)
    is_handle = models.BooleanField(default=False)
    
    

    def __str__(self):
        return f'{self.name} - {self.message}'