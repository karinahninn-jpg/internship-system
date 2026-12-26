 
from rest_framework.permissions import BasePermission, SAFE_METHODS
 
 
class IsStudentOrReadOnly(BasePermission):
    """
    Allow authenticated users to view internship requests.
    Allow students to change only their own requests.
    """
 
    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
        )
 
    def has_object_permission(self, request, view, obj):
 
        # Allow GET, HEAD, and OPTIONS requests
        if request.method in SAFE_METHODS:
            return True
 
        # Allow changes only to the owner's request
        return obj.student.user == request.user
 