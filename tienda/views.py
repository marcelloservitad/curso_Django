from django.shortcuts import render,get_object_or_404,redirect
from .models import Producto, MovimientoStock
from .forms import ProductoForm
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required


# Create your views here.
@login_required
def lista_productos(request):
    productos = Producto.objects.all().order_by('id')
    query=request.GET.get('q')
    if query:
        productos= productos.filter(nombre__icontains=query)
    return render(request, 'lista_productos.html', {'productos': productos, 'query':query,})


def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    return render(request, 'detalle_producto.html', {'producto': producto})

@login_required
def crear_producto(request):
    if request.method =='POST':
        form =ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            nombre=form.cleaned_data['nombre']
            precio=form.cleaned_data['precio']
            stock=form.cleaned_data['stock']
            categoria=form.cleaned_data['categoria']
            imagen=form.cleaned_data.get('imagen')

            producto= Producto(
                nombre=nombre,
                precio=precio,
                stock=stock,
                categoria=categoria,
                imagen=imagen
                )
            producto.save()
            return redirect('lista_productos')
    else:
        form= ProductoForm
    return render(request , 'formulario_producto.html', {'form':form, 'accion':'Crear'})

def login_view(request):
    if request.method== 'POST':
        username= request.POST.get('username')
        password= request.POST.get('password')
        user= authenticate(request, username=username, password= password)

        if user is not None:
            login(request,user)
            return redirect('lista_productos')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
    
    return render(request, 'login.html')

def logout_view(request):
    logout(request)

    return redirect('login')

@login_required
def registrar_movimiento(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    
    if request.method == 'POST':
        tipo = request.POST.get('tipo')
        cantidad = int(request.POST.get('cantidad', 0))
        observacion = request.POST.get('observacion', '')
        
        if cantidad > 0:
            # Registrar el movimiento
            MovimientoStock.objects.create(
                producto=producto,
                tipo=tipo,
                cantidad=cantidad,
                usuario=request.user,  # 👈 usuario logueado
                observacion=observacion
            )
            
            # Actualizar el stock del producto
            if tipo == 'ENTRADA':
                producto.stock += cantidad
            else:  # SALIDA
                if producto.stock >= cantidad:
                    producto.stock -= cantidad
                else:
                    messages.error(request, 'Stock insuficiente')
                    return redirect('detalle_producto', producto_id=producto.id)
            
            producto.save()
            messages.success(request, f'Movimiento registrado: {tipo} x{cantidad}')
            return redirect('detalle_producto', producto_id=producto.id)
    
    return render(request, 'registrar_movimiento.html', {'producto': producto})
