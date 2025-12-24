from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import RawMaterial
from .serializers import RawMaterialSerializer

@api_view(['GET'])
def raw_materials_list(request):
    materials = RawMaterial.objects.all()
    serializer = RawMaterialSerializer(materials, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def add_raw_material(request):
    serializer = RawMaterialSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)
