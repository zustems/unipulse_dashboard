from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('post/create/', views.post_create, name='post_create'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('posts/', views.student_posts, name='student_posts'),
    path('course-feedback/', views.course_feedback_list, name='course_feedback_list'),
    path('course-feedback/create/', views.course_feedback_create, name='course_feedback_create'),
    path('course-feedback/<int:pk>/', views.course_feedback_detail, name='course_feedback_detail'),
    path('chatbot/', views.chatbot, name='chatbot'),
    path('admin-report/', views.generate_report, name='admin_report'),
]
