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

    #______________levantamento_________________________
def levantamento(request):
    return render (request,"account/levantamento/levantamento.html")

def digitar_quantia(request):
    quantia = forms.Quantia
    return render (request,"account/levantamento/digitar_quantia.html",{
        "quantia": quantia
    })

def talao(request):
    return render (request,"account/levantamento/talao.html")
    #----------------------------------------------------

    #______________consulta_________________________
def consulta(request):
    return render (request,"account/consulta.html")

    #----------------------------------------------------

    #______________tranferencia_________________________
def tranferencia(request):
    return render (request,"account/tranferencia.html")

    #----------------------------------------------------

    #______________pagamento_________________________
def pagamento(request):
    return render (request,"account/pagamento.html")

    #----------------------------------------------------

    #______________outro_________________________
def outro(request):
    return render (request,"account/outro.html")

    #----------------------------------------------------
