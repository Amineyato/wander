from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('',                                  views.home,          name='home'),
    path('about/',                            views.about,         name='about'),
    path('search/',                           views.search,        name='search'),
    path('bundle/<int:bundle_id>/<int:hotel_pk>/', views.bundle_detail, name='bundle_detail'),
]
