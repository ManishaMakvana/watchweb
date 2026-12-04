from django.contrib import admin

from .models import cust_register,cust_login

# Register your models here.
@admin.register(cust_register)
class custregistadmin(admin.ModelAdmin):
    list_display = ('name','email','password','phone','city')

class custloginadmin(admin.ModelAdmin):
    list_display = ('email','password')