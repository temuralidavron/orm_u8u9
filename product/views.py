from django.db.models import Q
from django.shortcuts import render
from .models import Product


def orm_learning(requset):
    products=Product.objects.all()
    narxi_baland=Product.objects.filter(price__range=(5000,20000))
    kichik_narx=Product.objects.filter(id__lte=3)  #3 DAN KICHIKLAR yoki teng
    nosni_top=Product.objects.filter(name__icontains='nos')  # nos
    miqdor=Product.objects.filter(price__gt=20000,id__gte=5)
    orsiz=Product.objects.filter(Q(stock__lt=50) | Q(id__gte=3))
    qiymat=Product.objects.filter(id__gte=5).values('id','name')
    dict_putin=Product.objects.values_list("id", "name")
    soni=Product.objects.count()
    mavjud=Product.objects.filter(stock=0).exists()
    dublikat=Product.objects.values('price').distinct()


    context={
        'products':products,
        'exp_price':narxi_baland,
        'nosni_top':nosni_top,
        'miqdor':miqdor,
        'orsiz':orsiz,
        'qiymat':qiymat,
        'dict_putin':dict_putin,
        'soni':soni,
        'mavjud':mavjud,
        'duble':dublikat
    }

    return render(requset,'product/list.html',context)
