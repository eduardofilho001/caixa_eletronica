from django import forms

class Sessao(forms.Form):
    pin = forms.IntegerField(label="PIN", max_value= 9999, widget=forms.PasswordInput)

class Quantia(forms.Form):
    numero = forms.FloatField(max_value= 400000.00, widget=forms.NumberInput)