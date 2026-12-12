 
from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import InternshipRequest
 
User = get_user_model()
 
 
class StudentSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()
 
    class Meta:
        model = User
        fields = ['username', 'email', 'role']
 
    def get_role(self, obj):
        role = obj.groups.first()
        return role.name if role else 'No role'
 
 
class InternshipRequestSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
 
    class Meta:
        model = InternshipRequest
        fields = [
            'id',
            'student',
            'company_name',
            'position',
            'start_date',
            'end_date',
            'status',
            'created_at'
        ]
        read_only_fields = ['id', 'status', 'created_at']
 
    def validate(self, data):
        start_date = data.get('start_date')
        end_date = data.get('end_date')
 
        if start_date and end_date and start_date >= end_date:
            raise serializers.ValidationError(
                "Start date must be earlier than end date."
            )
 
        return data