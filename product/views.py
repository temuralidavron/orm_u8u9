from django.shortcuts import render
from .models import Product


def orm_learning(requset):
    products=Product.objects.all()
    narxi_baland=Product.objects.filter(price__range=(5000,20000))
    context={
        'products':products,
        'exp_price':narxi_baland
    }
    return render(requset,'product/list.html',context)
