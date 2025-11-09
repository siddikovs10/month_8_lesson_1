from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app.models import Product, Category
from app.serializers import ProductSerializer, CategorySerializer
from app.pagination import ProductPagination

class FirstAPIView(APIView):
    def get(self, request):
        print(request.GET)
        data = {
            "message": "Hello, this is my first API view!"
        }
        return Response(data, status=status.HTTP_200_OK)
    
    def post(self, request):
        body = request.data
        if body:
            data = {
                "message": "Data received successfully!"
            }
            return Response(data, status=status.HTTP_201_CREATED)
        data = {
                "message": "No data provided."
            }
        return Response(data, status=status.HTTP_404_NOT_FOUND)
    
class GetProductsAPIView(APIView):
    def get(self, request):
        products = Product.objects.all()
        
        pagination = ProductPagination()
        paginated_products = pagination.paginate_queryset(products, request)
        
        serializer = ProductSerializer(paginated_products, many=True)
        
        data = {
            "message": "Products retrieved successfully!",
            "status": True,
            "products": serializer.data
        }
        return Response(data, status=status.HTTP_200_OK)
    
class CreateProductAPIView(APIView):
    serializer_class = ProductSerializer
    def post(self, request):
        data = request.data
        serializer = self.serializer_class(data=data)
        serializer.is_valid(raise_exception=True)

        name = serializer.validated_data.get('name')
        price = serializer.validated_data.get('price')
        description = serializer.validated_data.get('description')
        product = Product.objects.create(
            name=name,
            price=price,
            description=description
        )
        data = {
            "message": "Product created successfully!",
            "status": True,
            "product": ProductSerializer(product).data
        }
        return Response(serializer.data)
    
class GetAllCategoriesView(APIView):
    def get(self, request):
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True, context={'request': request})

        data = {
            "status": True,
            "message": "All categories fetched succesfully",
            "data": serializer.data
        }

        return Response(data=data)
    
class CreateCategoryView(APIView):
    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        serializer.save()
        return Response(serializer.data)
    
class UpdateCategoryView(APIView):
    def put(self, request, pk):
        category = Category.objects.get(pk=pk)
        serializer = CategorySerializer(instance=category, data=request.data, partial=False)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)
    
    def patch(self, request, pk):
        category = Category.objects.get(pk=pk)
        serializer = CategorySerializer(instance=category, data=request.data, partial=False)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)
    
class DeleteCategoryView(APIView):
    def delete(self, request, pk):
        try:
            category = Category.objects.get(pk=pk)
            category.delete()
        except:
            return Response({"message": "There is not this pk"})
        return Response({"message": "Deleted"})
