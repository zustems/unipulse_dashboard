from django.contrib import admin
from .models import StudentPost, Resource, CourseFeedback

@admin.register(StudentPost)
class StudentPostAdmin(admin.ModelAdmin):
    list_display = ['student_name', 'post_type', 'created_at', 'is_relevant']
    list_filter = ['post_type', 'is_relevant', 'created_at']
    search_fields = ['student_name', 'post_content']

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'url']
    search_fields = ['title', 'description', 'tags']

@admin.register(CourseFeedback)
class CourseFeedbackAdmin(admin.ModelAdmin):
    list_display = ['student_name', 'course_name', 'created_at', 'relevance_score']
    list_filter = ['course_name', 'created_at']
    search_fields = ['student_name', 'course_name', 'feedback_content']
