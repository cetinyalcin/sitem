from django.urls import path
from . import views

urlpatterns=[
    path('',views.anasayfa,name='anasayfa'),
    path('buton/',views.buton,name='buton'),
    path('tablo/',views.tablo,name='tablo'),
    
]