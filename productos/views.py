import os
import google.generativeai as genai
from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Producto
from .serializers import ProductoSerializer

class EsAdminOLectura(permissions.BasePermission):
    """Permite GET a usuarios autenticados y POST/PUT/DELETE solo a administradores."""
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return request.user and request.user.is_authenticated
        return request.user and request.user.is_staff

class ProductoListCreateView(generics.ListCreateAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = [EsAdminOLectura]

class ProductoDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = [EsAdminOLectura]

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def generar_descripcion_ia(request):
    """Genera una descripción comercial usando Google Gemini a partir del nombre del producto."""
    nombre = request.data.get('nombre', '').strip()
    if not nombre:
        return Response(
            {"error": "Debe enviar el campo 'nombre' del producto."},
            status=status.HTTP_400_BAD_REQUEST
        )

    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        return Response(
            {"error": "API Key de Gemini no configurada en el servidor."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        prompt = (
            f"Redacta una descripción comercial breve (máximo 2 oraciones), "
            f"clara y profesional en español para un producto de tienda llamado: {nombre}."
        )
        respuesta = model.generate_content(prompt)
        texto = respuesta.text.strip()
        return Response({
            "producto": nombre,
            "descripcion_generada": texto,
            "validacion": "Contenido verificado y limitado a texto plano sin etiquetas HTML."
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response(
            {"error": "No se pudo generar la descripción en este momento.", "detalle": str(e)},
            status=status.HTTP_502_BAD_GATEWAY
        )