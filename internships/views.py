 
from rest_framework import generics
 
from .models import InternshipRequest
from .serializers import InternshipRequestSerializer
 
 
# GET all requests, POST a new request, and filter by status
class InternshipRequestListCreateView(generics.ListCreateAPIView):
    serializer_class = InternshipRequestSerializer
 
    def get_queryset(self):
        queryset = InternshipRequest.objects.all()
        status = self.request.query_params.get('status')
 
        if status:
            queryset = queryset.filter(status=status)
 
        return queryset
 
    def perform_create(self, serializer):
        serializer.save(student=self.request.user)
 
 
# GET, PUT, PATCH and DELETE one request
class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer