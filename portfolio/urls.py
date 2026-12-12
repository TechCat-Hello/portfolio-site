from django.urls import path
from . import views


app_name = 'portfolio'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('apps/', views.project_list, name='apps_list'),
    path('inventory-app/', views.inventory_detail_view, name='inventory_detail'),
    path('contact/', views.contact, name='contact'),
    # slugによる詳細ページ。catch-allなので必ず最後に置く
    path('<slug:slug>/', views.project_detail, name='project_detail'),
]
