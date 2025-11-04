from django.db import models

# Create your models here.
class Categoria(models.Model):
    tipo = [
        ('entretenimiento', 'Entretenimiento'),
        ('actualidad', 'Actualidad'),
        ('cocina', 'Cocina'),
        ('bricolaje', 'Bricolaje'),
        ('cursos', 'Cursos'),
        ('tecnologia', 'Tecnologia'),
    ]
    nombre = models.CharField(max_length=15, choices=tipo, unique=True)
    #imagen = models.ImageField()
    def __str__(self):
        return self.nombre

class Plataforma(models.Model):
    nombre = models.CharField(max_length=20, default='Desconocido')
    imagen = models.ImageField(upload_to='img',blank=True,null=True,verbose_name='Image')
    def __str__(self):
        return self.nombre

class Video(models.Model):
    nombre = models.CharField(max_length=125)
    descripcion = models.TextField()
    fecha_entrada = models.DateField()
    duracion = models.DurationField()
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    plataformas = models.ManyToManyField(Plataforma)
    url = models.URLField()
    visitas = models.IntegerField(default=0)
    fotoVideo = models.ImageField(upload_to='img', blank=True, null=True, verbose_name='FotoVideo')
    def __str__(self):
        return self.nombre