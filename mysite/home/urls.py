from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path('normal-form/', views.normal_form_view, name='normal_form'),
    path('ajax-form/', views.ajax_form_view, name='ajax_form'),
]
