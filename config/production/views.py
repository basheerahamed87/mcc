from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import ProductionBatch
from .serializers import ProductionBatchSerializer

@api_view(['GET'])
def production_batches(request):
    batches = ProductionBatch.objects.all()
    serializer = ProductionBatchSerializer(batches, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def create_batch(request):
    serializer = ProductionBatchSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)
