from django.shortcuts import get_object_or_404, get_list_or_404
from django.shortcuts import render
from .models import Categoria, Plataforma, Video

# Portada de la web
def index_TopVideo(request):
	categorias = Categoria.objects.all()
	cat_videos = []

	for cat in categorias:
		v_mas_visto = Video.objects.filter(categoria=cat).order_by("-visitas").first()
		cat_videos.append((cat, v_mas_visto))
	
	context = {"cat_videos": cat_videos}
	return render(request, "index.html", context)

# Lista de videos
def index_videos(request):
	videos = get_list_or_404(Video.objects.order_by('nombre'))
	context = {"videos": videos}
	return render(request, "lista_videos.html", context)

# Detalles de video
def show_video(request, video_id):
	video = get_object_or_404(Video, pk=video_id)
	video.visitas += 1
	video.save()
	context = {"detalle_video": video}
	return render(request, "video.html", context)

# Lista de categorias
def index_categorias(request):
	categorias = get_list_or_404(Categoria.objects.order_by('nombre'))
	context = {"categorias": categorias}
	return render(request, "lista_categorias.html", context)

# Detalles de categoria
def show_categoria(request, categoria_id):
	categoria = get_object_or_404(Categoria, pk=categoria_id)
	videos = Video.objects.filter(categoria=categoria)
	context = {"categoria": categoria, "videos": videos}
	return render(request, "categoria.html", context)

# Lista de plataformas
def index_plataformas(request):
	plataformas = get_list_or_404(Plataforma.objects.order_by('nombre'))
	context = {"plataformas": plataformas}
	return render(request, "lista_plataformas.html", context)

# Detalles de plataforma
def show_plataforma(request, plataforma_id):
	plataforma = get_object_or_404(Plataforma, pk=plataforma_id)
	videos = Video.objects.filter(plataformas=plataforma)
	context = {"plataforma": plataforma, "videos": videos}
	return render(request, "plataforma.html", context)