from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from ..models import Course
from ..serializers import CourseSerializer
from ..pagination import DefaultPagination


class CourseListView(APIView):
    pagination_class = DefaultPagination
    def get(self, request):
        search = request.GET.get('search', '')
        queryset = Course.objects.filter(Q(title__icontains=search) | Q(description__icontains=search)).order_by('-id')
        paginator = self.pagination_class()
        result = paginator.paginate_queryset(queryset, request)
        serializer = CourseSerializer(result, many=True)
        return paginator.get_paginated_response(serializer.data)


class CourseCreateView(APIView):
    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CourseDetailView(APIView):
    def get(self, request, pk):
        course = Course.objects.get(id=pk)
        serializer = CourseSerializer(course)
        return Response(serializer.data)


class CourseUpdateView(APIView):
    def put(self, request, pk):
        course = Course.objects.get(id=pk)
        serializer = CourseSerializer(course, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CourseDeleteView(APIView):
    def delete(self, request, pk):
        Course.objects.get(id=pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)