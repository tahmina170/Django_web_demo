from django.urls import path
from product_app.views import *
urlpatterns = [
    path("",dashboard_view,name='dashboard'),
    path("product/",product_list_view,name='product')
]
