from django.urls import path
from . import views

urlpatterns = [
    # .................. FUNÇÕES INICIAIS ..........................
        path('', views.index, name="index"),
        path('other_options', views.other_options, name="other_options"),
    # ..............................................................
    
    #................... FUNÇÕES DA CONTA .........................
        path('option_list_init/', views.option_list_init, name="option_list_init"),
    
    #____________________ LEVANTAMENTO ______________________
        path('levantamento/', views.levantamento, name="levantamento"),
        path('digitar_quantia/', views.digitar_quantia, name="digitar_quantia"),
        path('talao/', views.talao, name="talao"),
    #--------------------------------------------------------
    
        path('consulta/', views.consulta, name="consulta"),
        path('tranferencias/', views.tranferencia, name="tranferencias"),
        path('pagamentos/', views.pagamento, name="pagamentos"),
        path('outros/', views.outro, name="outros"),

]
