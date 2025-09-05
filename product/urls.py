from django.urls import path

from product import views

urlpatterns=[
    path('',views.orm_learning,name='list'),
]