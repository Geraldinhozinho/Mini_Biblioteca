from django.urls import path
from .views import CreateUserView, Login, Logout

app_name = 'users'

urlpatterns = [
    path('login/', Login.as_view(), name='login'),
    path('logout/', Logout.as_view(), name='logout'),
    path('register/', CreateUserView.as_view(), name='register'),
]