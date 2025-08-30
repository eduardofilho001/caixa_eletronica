from django.urls import path
from . import views

urlpatterns = [
        # _____________ FUNÇÕES INICIAIS________________________
    path('', views.index, name="index"),
    path('other_options', views.other_options, name="other_options"),
    
        #______________FUNÇÕES DA CONTA_________________________
    path('option_list_init', views.option_list_init, name="option_list_init"),
]
