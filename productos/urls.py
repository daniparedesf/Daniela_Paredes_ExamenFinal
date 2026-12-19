from django.urls import path
from .views import ProductoListCreateView, ProductoDetailView, generar_descripcion_ia

urlpatterns = [
    path('productos/', ProductoListCreateView.as_view(), name='producto-list-create'),
    path('productos/<int:pk>/', ProductoDetailView.as_view(), name='producto-detail'),
    path('productos/generar-descripcion/', generar_descripcion_ia, name='generar-descripcion-ia'),
]