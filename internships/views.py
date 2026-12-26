 
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from .permissions import IsStudentOrReadOnly

 
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
 
from .models import StudentProfile, InternshipRequest
from .serializers import (
    StudentProfileSerializer,
    InternshipRequestSerializer
)
 
 
class StudentProfileViewSet(viewsets.ModelViewSet):
    queryset = StudentProfile.objects.all()
    serializer_class = StudentProfileSerializer
 
 
class InternshipRequestViewSet(viewsets.ModelViewSet):
    queryset = InternshipRequest.objects.select_related(
        'student__user'
    ).all()
 
    serializer_class = InternshipRequestSerializer

    permission_classes = [IsStudentOrReadOnly]
 
 
    # Search and Filter Configuration
    filter_backends = [DjangoFilterBackend, SearchFilter]
 
    # Filter internship requests by status
    filterset_fields = ['status']
 
    # Search internship requests by company name
    search_fields = ['company_name']
 
    @action(detail=True, methods=['post'], url_path='approve')
    def approve(self, request, pk=None):
        internship = self.get_object()
 
        internship.status = 'APPROVED'
        internship.save()
 
        return Response({
            'message': 'Internship request approved successfully.',
            'data': self.get_serializer(internship).data
        }, status=status.HTTP_200_OK)
 