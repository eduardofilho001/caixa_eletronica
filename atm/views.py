from django.shortcuts import render
#from django.http import HttpResponse
from . import forms

# _____________ FUNÇÕES INICIAIS________________________
def index(request):
    form = forms.Sessao
    return render(request, "index.html", {
        "form": form
    })

def other_options(request):
    return render(request, "other_options.html")


#______________FUNÇÕES DA CONTA_________________________
def option_list_init(request):
    return render (request,"account/option_list_init.html")
