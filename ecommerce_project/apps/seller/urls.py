from django.urls import path
from . import views

app_name = 'seller'   # 🔥 IMPORTANT

urlpatterns = [
    path('dashboard/', views.seller_dashboard, name='dashboard'),
]