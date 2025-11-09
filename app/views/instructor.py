from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from ..models import Instructor
from ..serializers import InstructorSerializer
from ..pagination import DefaultPagination


class InstructorListView(APIView):
    pagination_class = DefaultPagination

    def get(self, request):
        search = request.GET.get('search', '')
        queryset = Instructor.objects.filter(
        Q(full_name__icontains=search) | Q(specialization__icontains=search)
        ).order_by('-id')
        paginator = self.pagination_class()
        result = paginator.paginate_queryset(queryset, request)
        serializer = InstructorSerializer(result, many=True)
        return paginator.get_paginated_response(serializer.data)


class InstructorCreateView(APIView):
    def post(self, request):
        serializer = InstructorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class InstructorDetailView(APIView):
    def get(self, request, pk):
        instructor = Instructor.objects.get(id=pk)
        serializer = InstructorSerializer(instructor)
        return Response(serializer.data)


class InstructorUpdateView(APIView):
    def put(self, request, pk):
        instructor = Instructor.objects.get(id=pk)
        serializer = InstructorSerializer(instructor, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class InstructorDeleteView(APIView):
    def delete(self, request, pk):
        Instructor.objects.get(id=pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)