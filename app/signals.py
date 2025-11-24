from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Product, Comment, Order, Category




@receiver(post_save, sender=Product)
def after_product_saved(sender, instance, created, **kwargs):
    if created:
        print(
            "Yangi product yaratildi:", 
            instance.name,
            instance.image,
            instance.price,
            instance.category
            )
    else:
        print("Product yangilandi:", instance.name)




@receiver(post_save, sender=Comment)
def after_product_saved(sender, instance, created, **kwargs):
    if created:
        print(
            "Yangi comment yuborildi:", instance.message)
    else:
        print("Comment yangilandi:", instance.message)



@receiver(post_save, sender=Order)
def after_product_saved(sender, instance, created, **kwargs):
    if created:
        print(
            "Yangi order yuborildi:",
            instance.quantity,
            instance.product)
    else:
        print(
            "Order yangilandi:", 
            instance.quantity,
            instance.product)




@receiver(post_save, sender=Category)
def after_product_saved(sender, instance, created, **kwargs):
    if created:
        print("Yangi category qoshildi:", instance.title)
    else:
        print("Category  yangilandi:", instance.title)



@receiver(post_delete, sender=Product)
def delete_product_image(sender, instance, **kwargs):
    if instance.image:
        instance.image.delete(save=False)




@receiver(post_delete, sender=Comment)
def delete_comment_image(sender, instance, **kwargs):
    if instance.image:
        instance.image.delete(save=False)