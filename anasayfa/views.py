from django.shortcuts import render

# Create your views here.
def anasayfa(request):
    return render(request,'anasayfa.html')
def buton(request):
    return render(request,'buton.html')
def tablo(request):
    return render(request,'tablo.html')