from django.urls import path
from . import views

app_name = 'fiscal'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('recettes/', views.liste_recettes, name='liste_recettes'),
    path('recettes/ajouter/', views.ajouter_recette, name='ajouter_recette'),
    path('recettes/modifier/<int:pk>/', views.modifier_recette, name='modifier_recette'),
    path('recettes/supprimer/<int:pk>/', views.supprimer_recette, name='supprimer_recette'),
    path('contribuable/<int:pk>/', views.detail_contribuable, name='detail_contribuable'),
    path('api/stats-recettes/', views.api_stats_recettes, name='api_stats_recettes'),
    
    # URLs pour la gestion des contribuables (Agent du Trésor uniquement)
    path('contribuables/', views.liste_contribuables, name='liste_contribuables'),
    path('contribuables/ajouter/', views.ajouter_contribuable, name='ajouter_contribuable'),
    path('contribuables/modifier/<int:pk>/', views.modifier_contribuable, name='modifier_contribuable'),
    path('contribuables/supprimer/<int:pk>/', views.supprimer_contribuable, name='supprimer_contribuable'),
    
    # URLs pour la gestion des types d'impôt (Agent du Trésor uniquement)
    path('types-impot/', views.liste_types_impot, name='liste_types_impot'),
    path('types-impot/ajouter/', views.ajouter_type_impot, name='ajouter_type_impot'),
    path('types-impot/modifier/<int:pk>/', views.modifier_type_impot, name='modifier_type_impot'),
    path('types-impot/supprimer/<int:pk>/', views.supprimer_type_impot, name='supprimer_type_impot'),
]
