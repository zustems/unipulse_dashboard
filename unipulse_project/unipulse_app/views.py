from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import StudentPost, Resource, CourseFeedback
from .forms import StudentPostForm, CourseFeedbackForm
from .utils import (
    get_trending_topics,
    suggest_resources,
    analyze_course_feedback,
    filter_post,
    chatbot_response,
    extract_entities
)

def home(request):
    return render(request, 'unipulse_app/home.html')

def post_create(request):
    if request.method == 'POST':
        form = StudentPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            # Filter inappropriate content
            post.is_relevant = filter_post(post.post_content)
            post.save()
            
            # Get resource suggestions
            suggested_resources = suggest_resources(post.post_content)
            return render(request, 'unipulse_app/post_create.html', {
                'form': StudentPostForm(),
                'suggested_resources': suggested_resources,
                'success': True
            })
    else:
        form = StudentPostForm()
    
    return render(request, 'unipulse_app/post_create.html', {'form': form})

def dashboard(request):
    recent_posts = StudentPost.objects.filter(is_relevant=True).order_by('-created_at')[:50]
    trending_topics = get_trending_topics(recent_posts)
    
    return render(request, 'unipulse_app/dashboard.html', {
        'trending_topics': trending_topics,
        'recent_posts': recent_posts[:10]
    })

def student_posts(request):
    posts = StudentPost.objects.filter(is_relevant=True).order_by('-created_at')
    
    # Add suggested resources for each post
    posts_with_resources = []
    for post in posts:
        suggested_resources = suggest_resources(post.post_content)
        posts_with_resources.append({
            'post': post,
            'suggested_resources': suggested_resources
        })
    
    return render(request, 'unipulse_app/student_posts.html', {
        'posts_with_resources': posts_with_resources
    })

def course_feedback_list(request):
    feedback_list = CourseFeedback.objects.all().order_by('-created_at')
    return render(request, 'unipulse_app/course_feedback_list.html', {
        'feedback_list': feedback_list
    })

def course_feedback_create(request):
    if request.method == 'POST':
        form = CourseFeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            # Analyze feedback for summary and relevance
            summary, relevance_score = analyze_course_feedback(feedback.feedback_content)
            feedback.summary = summary
            feedback.relevance_score = relevance_score
            feedback.save()
            return redirect('course_feedback_list')
    else:
        form = CourseFeedbackForm()
    
    return render(request, 'unipulse_app/course_feedback_create.html', {'form': form})

def course_feedback_detail(request, pk):
    feedback = get_object_or_404(CourseFeedback, pk=pk)
    return render(request, 'unipulse_app/course_feedback_detail.html', {
        'feedback': feedback
    })

def chatbot(request):
    response = None
    if request.method == 'POST':
        query = request.POST.get('query', '')
        response = chatbot_response(query)
    
    return render(request, 'unipulse_app/chatbot.html', {'response': response})

def generate_report(request):
    posts = StudentPost.objects.filter(is_relevant=True).order_by('-created_at')
    
    posts_with_entities = []
    for post in posts:
        entities = extract_entities(post.post_content)
        posts_with_entities.append({
            'post': post,
            'entities': entities
        })
    
    return render(request, 'unipulse_app/admin_report.html', {
        'posts_with_entities': posts_with_entities
    })
