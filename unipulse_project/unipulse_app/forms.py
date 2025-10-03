from django import forms
from .models import StudentPost, CourseFeedback

class StudentPostForm(forms.ModelForm):
    class Meta:
        model = StudentPost
        fields = ['student_name', 'post_content', 'post_type']
        widgets = {
            'student_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your name'}),
            'post_content': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Enter your feedback, question, or suggestion'}),
            'post_type': forms.Select(attrs={'class': 'form-control'}),
        }

class CourseFeedbackForm(forms.ModelForm):
    class Meta:
        model = CourseFeedback
        fields = ['student_name', 'course_name', 'feedback_content']
        widgets = {
            'student_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your name'}),
            'course_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter course name'}),
            'feedback_content': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Enter your course feedback'}),
        }
