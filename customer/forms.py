from django import forms
from .models import cust_register , cust_login

class cust_register_form(forms.ModelForm):
    class Meta:
        model = cust_register
        fields = ['name','email','password','phone','city']

class cust_login_form(forms.ModelForm):
    class Meta:
        model = cust_login
        fields = ['email','password']