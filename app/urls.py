from django.urls import path
from .views import home, detail, filter_by, order, comment
from .filter import search, rating
app_name = 'app'

urlpatterns = [
    path('', home, name = 'home' ),
    path('category/<int:category_id>', home, name = 'category_filter'),
    path('detail/<int:product_id>/', detail, name = 'detail'),
    path('filter/<str:filter_type>', filter_by, name = 'filter'),
    path('search/q=', search, name = 'search'),
    path('detail/<int:pk>/orders', order, name='order'),
    path('detail/<int:product_id>/comments', comment, name = 'comments'),
    path('rating/', rating, name = 'rating')
]