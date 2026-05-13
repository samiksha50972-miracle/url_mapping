from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def veg(request):
    return HttpResponse('''<center><h1>VEG MENU</h1></center>
                        <center><h2>1.PANEER CURRY<h2></center>
                        <center><h2>2.VEG THALI<h2></center>
                        <center><h2>3.PULAO</h2></center>''');
    
def non_veg(request):
    return HttpResponse('''<center><h1>NON-VEG ITEMS</h1><h2>1.CHICKEN CURRY<h2><h2>2.BIRYANI</h2><center>''')    

def dessert(request):
    return HttpResponse('''DESSERT\n1.Chocolata Lava\n2.Ice-cream''')

