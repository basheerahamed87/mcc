from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Equipment
from .serializers import EquipmentSerializer

@api_view(['GET'])
def equipment_list(request):
    equipments = Equipment.objects.all()
    serializer = EquipmentSerializer(equipments, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def add_equipment(request):
    serializer = EquipmentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)
