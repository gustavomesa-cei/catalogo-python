from django.shortcuts import render, get_object_or_404, redirect
from .models import Libro, Autor, Categoria
from .forms import LibroForm, AutorForm, CategoriaForm
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm 
from django.contrib.auth.decorators import permission_required

def vista_inicio(request):
    return render(request, 'inicio.html')

## VISTAS DE LIBROS
def vista_listado_libros(request):
    todos_los_libros = Libro.objects.all()
    return render(request, 'libros/lista.html', {'libros': todos_los_libros})

def vista_detalle_libro(request, id_libro):
    libro_seleccionado = get_object_or_404(Libro, id=id_libro)
    return render(request, 'libros/detalle.html', {'libro': libro_seleccionado})

@permission_required('catalogo.add_libro', raise_exception=True)
def vista_crear_libro(request):
    if request.method == "POST":
        form = LibroForm(request.POST)
        if form.is_valid():
            form.save() 
            return redirect('catalogo')
    else:
        form = LibroForm()
        
    return render(request, 'libros/formulario.html', {'form': form})

@permission_required('catalogo.change_libro', raise_exception=True)
def vista_editar_libro(request, id_libro):
    libro_viejo = get_object_or_404(Libro, id=id_libro)
    if request.method == "POST":
        form = LibroForm(request.POST, instance=libro_viejo)
        if form.is_valid():
            form.save()
            return redirect('detalle', id_libro=libro_viejo.id)
    else:
        form = LibroForm(instance=libro_viejo)
    return render(request, 'libros/formulario.html', {'form': form})

@permission_required('catalogo.delete_libro', raise_exception=True)
def vista_borrar_libro(request, id_libro):
    libro = get_object_or_404(Libro, id=id_libro)
    if request.method == "POST":
        libro.delete()
        return redirect('libros')
    return render(request, 'libros/confirmar_borrado.html', {'libro': libro})

### VISTAS DE AUTORES
def vista_listado_autores(request):
    todos_los_autores = Autor.objects.all()
    return render(request, 'autores/lista.html', {'autores': todos_los_autores})

def vista_detalle_autor(request, id_autor):
    autor_seleccionado = get_object_or_404(Autor, id=id_autor)
    return render(request, 'autores/detalle.html', {'autor': autor_seleccionado})

@permission_required('catalogo.add_autor', raise_exception=True)
def vista_crear_autor(request):
    if request.method == "POST":
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save() 
            return redirect('autores')
    else:
        form = AutorForm()
        
    return render(request, 'autores/formulario.html', {'form': form})

@permission_required('catalogo.change_autor', raise_exception=True)
def vista_editar_autor(request, id_autor):
    autor_viejo = get_object_or_404(Autor, id=id_autor)
    if request.method == "POST":
        form = AutorForm(request.POST, instance=autor_viejo)
        
        if form.is_valid():
            form.save()
            return redirect('detalle_autor', id_autor=autor_viejo.id)
    else:
        form = AutorForm(instance=autor_viejo) # Formulario YA relleno
    return render(request, 'autores/formulario.html', {'form': form})

@permission_required('catalogo.delete_autor', raise_exception=True)
def vista_borrar_autor(request, id_autor):
    autor = get_object_or_404(Autor, id=id_autor)
    if request.method == "POST":
        autor.delete()
        return redirect('autores')
    return render(request, 'autores/confirmar_borrado.html', {'autor': autor})


### VISTAS DE CATEGORIAS
def vista_listado_categorias(request):
    todas_las_categorias = Categoria.objects.all()
    return render(request, 'categorias/lista.html', {'categorias': todas_las_categorias})

def vista_detalle_categoria(request, id_categoria):
    categoria_seleccionada = get_object_or_404(Categoria, id=id_categoria)
    return render(request, 'categorias/detalle.html', {'categoria': categoria_seleccionada})

@permission_required('catalogo.add_categoria', raise_exception=True)
def vista_crear_categoria(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save() 
            return redirect('categorias')
    else:
        form = CategoriaForm()
        
    return render(request, 'categorias/formulario.html', {'form': form})

@permission_required('catalogo.change_categoria', raise_exception=True)
def vista_editar_categoria(request, id_categoria):
    categoria_vieja = get_object_or_404(Categoria, id=id_categoria)
    if request.method == "POST":
        form = CategoriaForm(request.POST, instance=categoria_vieja)
        
        if form.is_valid():
            form.save()
            return redirect('detalle_categoria', id_categoria=categoria_vieja.id)
    else:
        form = CategoriaForm(instance=categoria_vieja) # Formulario YA relleno
    return render(request, 'categorias/formulario.html', {'form': form})

@permission_required('catalogo.delete_categoria', raise_exception=True)
def vista_borrar_categoria(request, id_categoria):
    categoria = get_object_or_404(Categoria, id=id_categoria)
    if request.method == "POST":
        categoria.delete()
        return redirect('categorias')
    return render(request, 'categorias/confirmar_borrado.html', {'categoria': categoria})


def registro(request):
  if request.method == "POST":
    form = UserCreationForm(request.POST)
    if form.is_valid():
      user = form.save()
      login(request, user)
      return redirect("catalogo")
  else:
    form = UserCreationForm()
  return render(request, "registration/registro.html", {"form": form})
