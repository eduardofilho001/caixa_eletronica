from django import forms

class Sessao(forms.Form):
    pin = forms.IntegerField(label="PIN", max_value= 9999, widget=forms.PasswordInput)
