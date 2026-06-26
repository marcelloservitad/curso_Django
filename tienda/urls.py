from django.urls import path
from . import views

urlpatterns= [
    path('', views.lista_productos, name="lista_productos"),
    path('productos/', views.lista_productos, name="lista_productos"),
    path('productos/<int:producto_id>/', views.detalle_producto, name="detalle_producto"),
    path('crear/', views.crear_producto, name="crear_producto"),
    path('login/',views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('movimiento/<int:producto_id>/', views.registrar_movimiento, name='registrar_movimiento'),
]