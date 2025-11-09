from rest_framework import serializers
from rest_framework import status
from .models import Category, Book, Product, Course, Instructor

class ProductSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100)
    price = serializers.IntegerField()
    description = serializers.CharField()

    def validate_name(self, value):
        if value.isdigit():
            raise serializers.ValidationError("Name cannot be entirely numeric.", code=status.HTTP_406_NOT_ACCEPTABLE)
        return value
    
    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Price must be a positive integer.", code=status.HTTP_406_NOT_ACCEPTABLE)
        return value
    
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"
        
class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        exclude = ["id", ]
        


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'


class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        fields = '__all__'