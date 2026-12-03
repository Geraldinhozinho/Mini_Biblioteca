"""
URL configuration for Mini_biblioteca project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf.urls.static import static

from django.contrib import admin
from django.urls import path, include

from Mini_biblioteca import settings
from biblioteca.views import Redirecionamento

urlpatterns = [
    path('', Redirecionamento.as_view(), name='redirecionamento'), 
    #coloquei isso para fazer um redirecionamento para a página de livros quando o usuário acessar a raiz 
    #do site, por que eu queria usar os préfixos nas urls raiz, biblioteca/ e users/.
    
    path('admin/', admin.site.urls),
    path('biblioteca/',include('biblioteca.urls')),
    path('users/', include('users.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)