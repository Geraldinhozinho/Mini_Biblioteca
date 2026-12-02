from django.urls import path
from .views import Login

app_name = 'users'

urlpatterns = [
    path('login/', Login.as_view(), name='login'),
    path('logout/', Login.as_view(), name='logout'),
]