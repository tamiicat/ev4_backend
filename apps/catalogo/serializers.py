from rest_framework import serializers
from .models import Paquete


class PaqueteSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)

    class Meta:
        model = Paquete
        fields = [
            'id',
            'nombre',
            'slug',
            'categoria',
            'categoria_nombre',
            'descripcion',
            'precio_paquete',
            'cupos_disponibles',
            'estado',
            'activo',
            'fecha_inicio',
            'fecha_fin',
        ]