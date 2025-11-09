from rest_framework import serializers
from .models import Student, Course, Teacher

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

    def validate_name(self, value):
        if not value.isalpha():
            raise serializers.ValidationError("Name must contain only alphabetic characters.")
        return value

    def validate_age(self, value):
        if value < 0:
            raise serializers.ValidationError("Age must be a positive integer.")
        return value
    
    def validate_grade(self, value):
        valid_grades = ['A', 'B', 'C', 'D', 'F']
        if value not in valid_grades:
            raise serializers.ValidationError(f"Grade must be one of {valid_grades}.")
        return value


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'

    def validate_title(self, value):
        if len(value) < 5:
            raise serializers.ValidationError("Title must be at least 5 characters long.")
        return value
    
    def validate_description(self, value):
        if len(value) < 10:
            raise serializers.ValidationError("Description must be at least 10 characters long.")
        return value

    def validate_credits(self, value):
        if value <= 0:
            raise serializers.ValidationError("Credits must be a positive integer.")
        return value

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'

    def validate_name(self, value):
        if not value.isalpha():
            raise serializers.ValidationError("Name must contain only alphabetic characters.")
        return value
    
    def validate_subject(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Subject must be at least 3 characters long.")
        return value
    
    def validate_experience(self, value):
        if value < 0:
            raise serializers.ValidationError("Experience must be a non-negative integer.")
        return value