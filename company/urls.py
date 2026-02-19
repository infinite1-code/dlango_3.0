

from django.contrib import admin
from django.urls import path
from company import views


urlpatterns = [
    path('', views.index, name='index'),
    path('index/', views.index, name='index'),
    path('venue/' , views.venue , name='venue'),
    path('contact/', views.contact, name='contact')
    ,path('privacy/', views.privacy, name='privacy')
    ,path('terms/', views.terms, name='terms')
    ,path('buy-tickets/', views.buy_tickets, name='buy-tickets'),
    path('speaker-details/', views.speaker_details, name='speaker-details'),
    path('404/', views.not_found, name='404'),

]

