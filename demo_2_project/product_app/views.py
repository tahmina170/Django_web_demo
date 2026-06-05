from django.shortcuts import render
from django.db.models import Q
from product_app.models import *
# Create your views here.
def dashboard_view (req):
    product_data = ProductDataModel.objects.all()
    search_data =req.GET.get("search_data")
    if search_data:
        product_data =ProductDataModel.objects.filter(
            Q(name__icontains=search_data)|
            Q(category__icontains=search_data)

        )
    context={
    'products':product_data,
    'search_data':search_data
      
    }
    return render(req,'dashboard.html',context)
    


def product_list_view (req):
    product_data = ProductDataModel.objects.all()
    filter_data = req.GET.get("filter_data")

    if filter_data:
        product_data =ProductDataModel.objects.filter(status = filter_data)
    context={
    'products': product_data,
    'filter_data':filter_data 
    }
    return render(req,'product_list.html',context)