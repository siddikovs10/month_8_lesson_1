from django.contrib import admin
from .models import Product, Category, Book, Instructor, Course
from unfold.admin import ModelAdmin

@admin.register(Product)
class ProductAdmin(ModelAdmin):
    list_display = ('id', 'name', 'price', 'description')
    search_fields = ('name', 'description')
    list_display_links = ('id', 'name')
    list_filter = ('price', )

@admin.register(Category)
class CategoryAdmin(ModelAdmin):
    list_display = ("name", )
    

@admin.register(Book)
class BookAdmin(ModelAdmin):
    list_display = ("name", "author")
    

@admin.register(Instructor)
class InstructorAdmin(ModelAdmin):
    list_display = ("full_name", "email", "phone")

@admin.register(Course)
class CourseAdmin(ModelAdmin):
    list_display = ("title", "description", "price")