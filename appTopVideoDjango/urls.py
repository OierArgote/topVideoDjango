from django.urls import path
from . import views

urlpatterns = [
 path('', views.index_TopVideo, name='index'),
 path('videos/', views.index_videos, name='lista_videos'),
 path('videos/<int:video_id>/', views.show_video, name='detalle_videos'),
 path('categorias/', views.index_categorias, name='lista_categorias'),
 path('categorias/<int:categoria_id>', views.show_categoria, name='detalle_categorias'),
 path('plataformas/', views.index_plataformas, name='lista_plataformas'),
 path('plataformas/<int:plataforma_id>', views.show_plataforma, name='detalle_plataformas'),
]