from django.urls import path
from app.views.first import FirstAPIView, GetProductsAPIView, CreateProductAPIView, GetAllCategoriesView, CreateCategoryView, UpdateCategoryView, DeleteCategoryView
from app.views.book import BookListView, BookCreateView, BookRetrieveUpdateDestroyView
from app.views.course import CourseListView, CourseDetailView, CourseCreateView, CourseUpdateView, CourseDeleteView
from app.views.instructor import InstructorListView, InstructorDetailView, InstructorCreateView, InstructorUpdateView, InstructorDeleteView

urlpatterns = [
    path('hello/', FirstAPIView.as_view()),
    path('products/', GetProductsAPIView.as_view()),
    path('products/create/', CreateProductAPIView.as_view()),
    path('categories/', GetAllCategoriesView.as_view()),
    path('category-create/', CreateCategoryView.as_view()),
    path('category-update/<int:pk>/', UpdateCategoryView.as_view()),
    path('category-delete/<int:pk>/', DeleteCategoryView.as_view()),
    
    path('books/', BookListView.as_view()),
    path('books/create/', BookCreateView.as_view()),
    path('books/<int:pk>/', BookRetrieveUpdateDestroyView.as_view()),
    
    path('courses/', CourseListView.as_view()),
    path('courses/create/', CourseCreateView.as_view()),
    path('courses/<int:pk>/', CourseDetailView.as_view()),
    path('courses/<int:pk>/update/', CourseUpdateView.as_view()),
    path('courses/<int:pk>/delete/', CourseDeleteView.as_view()),
    
    path('instructors/', InstructorListView.as_view()),
    path('instructors/create/', InstructorCreateView.as_view()),
    path('instructors/<int:pk>/', InstructorDetailView.as_view()),
    path('instructors/<int:pk>/update/', InstructorUpdateView.as_view()),
    path('instructors/<int:pk>/delete/', InstructorDeleteView.as_view()),
]