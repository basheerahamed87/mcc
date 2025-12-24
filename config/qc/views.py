from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import QCReport
from .serializers import QCReportSerializer

@api_view(['GET'])
def qc_reports(request):
    reports = QCReport.objects.all()
    serializer = QCReportSerializer(reports, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def create_qc_report(request):
    serializer = QCReportSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)
