from django.shortcuts import render
from django.http import HttpResponse
# from django.views.decorators.csrf import csrf_exempt
from .utils import generate_product_description

# Create your views here.
def home(request):
    return render(request,'home.html')

def generate_description(request):
    list=[]
    if request.method=='POST':
        name=request.POST.get("product_name")
        tone=request.POST.get("tone","").strip()
        list=generate_product_description(name,tone)
    return render(request,"descriptions.html",{"desc":list})

