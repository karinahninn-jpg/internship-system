 
from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import StudentProfile, InternshipRequest
 
 
class StudentProfileSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(
        queryset=get_user_model().objects.all(),
        write_only=True,
        required=False
    )
 
    full_name = serializers.CharField(
        source='user.get_full_name',
        read_only=True
    )
 
    email = serializers.EmailField(
        source='user.email',
        read_only=True
    )
 
    class Meta:
        model = StudentProfile
        fields = [
            'id',
            'user',
            'student_id',
            'full_name',
            'email',
            'gpa',
            'major'
        ]
 
    def validate_gpa(self, value):
        if value < 2.00:
            raise serializers.ValidationError(
                "GPA must be at least 2.00."
            )
        return value
 
 
class InternshipRequestSerializer(serializers.ModelSerializer):
    student = StudentProfileSerializer()
 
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
        read_only_fields = ['status', 'created_at']
 
    def create(self, validated_data):
        student_data = validated_data.pop('student')
 
        user = student_data.pop('user', None)
 
        if user is None:
            raise serializers.ValidationError({
                'student': 'A valid user ID is required to create a student profile.'
            })
 
        request = self.context.get('request')
 
        if request and user != request.user:
            raise serializers.ValidationError({
                'student': 'You can only create your own student profile.'
            })
 
        student = StudentProfile.objects.create(
            user=user,
            **student_data
        )
 
        internship = InternshipRequest.objects.create(
            student=student,
            **validated_data
        )
 
        return internship
 
    def update(self, instance, validated_data):
        student_data = validated_data.pop('student', None)
 
        if student_data:
            user = student_data.pop('user', None)
 
            if user is not None and user != instance.student.user:
                raise serializers.ValidationError({
                    'student': 'You cannot change the user linked to this profile.'
                })
 
            for attr, value in student_data.items():
                setattr(instance.student, attr, value)
 
            instance.student.save()
 
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
 
        instance.save()
        return instance
 
    def validate(self, data):
        start_date = data.get(
            'start_date',
            self.instance.start_date if self.instance else None
        )
 
        end_date = data.get(
            'end_date',
            self.instance.end_date if self.instance else None
        )
 
        if start_date and end_date and end_date <= start_date:
            raise serializers.ValidationError(
                "End date must be after start date."
            )
 
        return data
 