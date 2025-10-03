from django.db import models
from django.contrib.postgres.fields import JSONField
from django.db.models import JSONField

class StudentPost(models.Model):
    POST_TYPE_CHOICES = [
        ('feedback', 'Feedback'),
        ('question', 'Question'),
        ('suggestion', 'Suggestion'),
    ]
    
    student_name = models.CharField(max_length=100)
    post_content = models.TextField()
    post_type = models.CharField(max_length=20, choices=POST_TYPE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    is_relevant = models.BooleanField(default=True)
    sentiment = models.CharField(max_length=20, blank=True, null=True)
    related_topics = JSONField(blank=True, null=True)

    def __str__(self):
        return f"{self.student_name} - {self.post_type}"

class Resource(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    url = models.URLField()
    tags = models.CharField(max_length=500)

    def __str__(self):
        return self.title

class CourseFeedback(models.Model):
    student_name = models.CharField(max_length=100)
    course_name = models.CharField(max_length=100)
    feedback_content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    relevance_score = models.FloatField(blank=True, null=True)
    summary = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.student_name} - {self.course_name}"

