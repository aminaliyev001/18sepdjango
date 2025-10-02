from rest_framework import serializers
from .models import Student, Course


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'name', 'content']


class StudentSerializer(serializers.ModelSerializer):
    full_name   = serializers.SerializerMethodField(read_only=True)
    course_id   = serializers.PrimaryKeyRelatedField(
        source='course', queryset=Course.objects.all(),
        required=False, allow_null=True
    )
    course_name = serializers.CharField(source='course.name', read_only=True)

    class Meta:
        model = Student
        fields = [
            'id', 'first_name', 'last_name', 'email', 'age',
            'is_active', 'created_at', 'updated_at', 'full_name',
            'course_id', 'course_name',
        ]
        read_only_fields = ['created_at', 'updated_at']

    def get_full_name(self, obj):
        return obj.first_name + " " + obj.last_name

    def validate_age(self, value):
        if value < 5:
            raise serializers.ValidationError("Age must be at least 5")
        return value

    def validate(self, attrs):
        fn = attrs.get('first_name')
        ln = attrs.get('last_name')
        if fn and ln and fn.strip().lower() == ln.strip().lower():
            raise serializers.ValidationError("Student name cannot be the same as its surname")
        return attrs