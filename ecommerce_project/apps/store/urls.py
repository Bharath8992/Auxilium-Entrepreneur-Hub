from django.urls import path
from . import views

app_name = 'store'   # 🔥 VERY IMPORTANT

urlpatterns = [
    path('', views.home, name='home'),
]