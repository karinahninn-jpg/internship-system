 
from rest_framework import generics
 
from .models import InternshipRequest
from .serializers import InternshipRequestSerializer
 
 
# GET all requests and POST a new request
class InternshipRequestListCreateView(generics.ListCreateAPIView):
 
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer
 
    def perform_create(self, serializer):
        serializer.save(student=self.request.user)
 
 
# GET, PUT, PATCH and DELETE one request
class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
 
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer
 