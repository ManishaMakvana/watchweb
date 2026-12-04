from django.shortcuts import render,redirect 
from .forms import cust_register_form, cust_login_form
from manager .models import watchhome

# Create your views here.
def homepage(request):
     watch = watchhome.objects.all()
     return render(request,'index.html',{'watches':watch})

def detilswatch(request):
    if request.method=="GET":
        wname=request.GET.get("wname")
        watch = watchhome.objects.filter(wname=wname)
        return render(request,'details.html',{'watches':watch,})

     
# Create your views here.
def crgister_view(request):
    if request.method == 'POST':
        form = cust_register_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/login')
    else:
         form = cust_register_form()
         return render(request,'cust_register.html',{'form':form})

def clogin_view(request):
    if request.method == 'POST':
        form = cust_login_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
         form = cust_login_form()
         return render(request,'login.html',{'form':form})