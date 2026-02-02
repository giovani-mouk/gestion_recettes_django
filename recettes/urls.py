from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('recette/<int:recette_id>/', views.detail_recette, name='detail_recette'),
    path('ajouter/', views.ajouter_recette, name='ajouter_recette'),
]