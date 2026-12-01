"""
URL configuration for biblioteca_core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from catalogo import views
from catalogo.forms import CustomLoginForm

urlpatterns = [
    path('admin/', admin.site.urls),

    path("registro/", views.registro, name="registro"),
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="registration/login.html",
            authentication_form=CustomLoginForm,
        ),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    path('', views.vista_inicio, name='catalogo'),
    
    path('libros/', views.vista_listado_libros, name='libros'),
    path('libro/nuevo/', views.vista_crear_libro),
    path('libro/<str:id_libro>/', views.vista_detalle_libro, name='libro_detalle'),
    path('libro/<str:id_libro>/editar/', views.vista_editar_libro),
    path('libro/<str:id_libro>/borrar/', views.vista_borrar_libro),

    path('autores/', views.vista_listado_autores, name='autores'),
    path('autor/nuevo/', views.vista_crear_autor),
    path('autor/<str:id_autor>/', views.vista_detalle_autor, name='detalle_autor'),
    path('autor/<str:id_autor>/editar/', views.vista_editar_autor),
    path('autor/<str:id_autor>/borrar/', views.vista_borrar_autor),

    path('categorias/', views.vista_listado_categorias, name='categorias'),
    path('categoria/nuevo/', views.vista_crear_categoria),
    path('categoria/<str:id_categoria>/', views.vista_detalle_categoria, name='detalle_categoria'),
    path('categoria/<str:id_categoria>/editar/', views.vista_editar_categoria),
    path('categoria/<str:id_categoria>/borrar/', views.vista_borrar_categoria),
]

