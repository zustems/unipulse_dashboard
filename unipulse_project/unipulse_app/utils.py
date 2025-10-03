import re
import string
from collections import Counter

# Common English stop words for basic filtering
STOP_WORDS = {
    'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', "you're", 
    "you've", "you'll", "you'd", 'your', 'yours', 'yourself', 'yourselves', 'he', 
    'him', 'his', 'himself', 'she', "she's", 'her', 'hers', 'herself', 'it', 
    "it's", 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves', 
    'what', 'which', 'who', 'whom', 'this', 'that', "that'll", 'these', 'those', 
    'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 
    'having', 'do', 'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if', 
    'or', 'because', 'as', 'until', 'while', 'of', 'at', 'by', 'for', 'with', 
    'about', 'against', 'between', 'into', 'through', 'during', 'before', 'after', 
    'above', 'below', 'to', 'from', 'up', 'down', 'in', 'out', 'on', 'off', 'over', 
    'under', 'again', 'further', 'then', 'once', 'here', 'there', 'when', 'where', 
    'why', 'how', 'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other', 
    'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 
    'very', 's', 't', 'can', 'will', 'just', 'don', "don't", 'should', "should've", 
    'now', 'd', 'll', 'm', 'o', 're', 've', 'y', 'ain', 'aren', "aren't", 'couldn', 
    "couldn't", 'didn', "didn't", 'doesn', "doesn't", 'hadn', "hadn't", 'hasn', 
    "hasn't", 'haven', "haven't", 'isn', "isn't", 'ma', 'mightn', "mightn't", 
    'mustn', "mustn't", 'needn', "needn't", 'shan', "shan't", 'shouldn', "shouldn't", 
    'wasn', "wasn't", 'weren', "weren't", 'won', "won't", 'wouldn', "wouldn't"
}

# Inappropriate keywords for content filtering
INAPPROPRIATE_KEYWORDS = [
    'hate', 'stupid', 'idiot', 'dumb', 'worthless', 'useless', 'spam', 
    'scam', 'fraud', 'cheat', 'fake', 'nonsense', 'garbage', 'trash'
]

# Important course-related keywords for relevance scoring
COURSE_KEYWORDS = [
    'lecturer', 'professor', 'teacher', 'instructor', 'assignments', 
    'exams', 'tests', 'quizzes', 'homework', 'projects', 'clarity', 
    'difficulty', 'support', 'materials', 'resources', 'textbook', 
    'syllabus', 'grading', 'feedback', 'participation', 'attendance'
]

# Campus locations for entity extraction
CAMPUS_LOCATIONS = [
    'library', 'student union', 'lecture hall', 'sports complex', 
    'cafeteria', 'dormitory', 'classroom', 'lab', 'laboratory', 
    'campus center', 'admin building', 'parking lot'
]

# Chatbot responses mapping
CHATBOT_RESPONSES = {
    'library hours': "The main library is open from 8 AM to 10 PM on weekdays and 10 AM to 6 PM on weekends.",
    'wifi': "Campus WiFi: Connect to 'UniNetwork' with your student ID. For issues, contact IT support at ext. 5555.",
    'registration': "Course registration opens two weeks before each semester. Check the student portal for your specific registration date.",
    'tuition': "Tuition payment deadlines are posted on the student portal. Contact the bursar's office for payment plans.",
    'grades': "Final grades are typically posted within one week after finals. Check your student portal for updates.",
    'parking': "Student parking permits can be purchased online. Visitor parking is available in Lot B for $5/day.",
    'cafeteria': "The cafeteria serves breakfast 7-10 AM, lunch 11 AM-2 PM, and dinner 5-8 PM. Weekend hours may vary.",
    'advisor': "To contact your academic advisor, visit the Student Success Center or email advising@university.edu",
}

def get_trending_topics(posts, top_n=10):
    """
    Extract trending topics from student posts using basic frequency analysis.
    
    Args:
        posts: QuerySet of StudentPost objects
        top_n: Number of top topics to return
    
    Returns:
        List of tuples (topic, frequency)
    """
    all_text = ' '.join([post.post_content for post in posts])
    
    # Basic text processing
    words = all_text.lower().split()
    
    # Remove punctuation and filter stop words
    filtered_words = []
    for word in words:
        # Remove punctuation
        word = word.strip(string.punctuation)
        # Keep only alphabetic words and filter stop words
        if word and word.isalpha() and word not in STOP_WORDS:
            filtered_words.append(word)
    
    # Count word frequencies
    word_freq = Counter(filtered_words)
    
    # Return top N topics
    return word_freq.most_common(top_n)

def suggest_resources(post_content, top_n=3):
    """
    Suggest resources based on keyword matching with post content.
    
    Args:
        post_content: Text content from student post
        top_n: Number of top resources to return
    
    Returns:
        List of Resource objects
    """
    from .models import Resource
    
    # Process post content
    post_words = set(post_content.lower().split())
    
    resources = Resource.objects.all()
    resource_scores = []
    
    for resource in resources:
        # Combine description and tags for matching
        resource_text = f"{resource.description} {resource.tags}".lower()
        resource_words = set(resource_text.split())
        
        # Calculate overlap
        overlap = len(post_words.intersection(resource_words))
        resource_scores.append((resource, overlap))
    
    # Sort by overlap score and return top N
    resource_scores.sort(key=lambda x: x[1], reverse=True)
    return [resource for resource, score in resource_scores[:top_n] if score > 0]

def analyze_course_feedback(feedback_content):
    """
    Analyze course feedback for summary and relevance scoring.
    
    Args:
        feedback_content: Text content of course feedback
    
    Returns:
        Tuple of (summary, relevance_score)
    """
    # Simple summarization: extract first 2-3 sentences
    sentences = feedback_content.split('.')
    summary = '. '.join(sentences[:2]) + '.' if len(sentences) > 2 else feedback_content
    
    # Relevance scoring based on keyword presence
    content_lower = feedback_content.lower()
    keyword_count = sum(1 for keyword in COURSE_KEYWORDS if keyword in content_lower)
    
    # Normalize score to 0-1 range
    relevance_score = min(keyword_count / len(COURSE_KEYWORDS), 1.0)
    
    return summary, relevance_score

def filter_post(post_content):
    """
    Filter inappropriate posts based on keyword matching.
    
    Args:
        post_content: Text content to check
    
    Returns:
        Boolean: True if post is relevant, False if inappropriate
    """
    content_lower = post_content.lower()
    
    for keyword in INAPPROPRIATE_KEYWORDS:
        if keyword in content_lower:
            return False
    
    return True

def chatbot_response(query):
    """
    Generate chatbot response based on rule-based keyword matching.
    
    Args:
        query: User's question/query
    
    Returns:
        Response string
    """
    query_lower = query.lower()
    
    # Check for matching keywords
    for keyword, response in CHATBOT_RESPONSES.items():
        if keyword in query_lower:
            return response
    
    # Default response for no matches
    return "I'm sorry, I don't have information about that. Please contact the student services office for assistance."

def extract_entities(post_content):
    """
    Extract named entities (dates, places, people) from post content.
    
    Args:
        post_content: Text content to analyze
    
    Returns:
        Dictionary with entities categorized
    """
    entities = {
        'people': [],
        'places': [],
        'dates': []
    }
    
    # Extract dates using regex patterns
    date_patterns = [
        r'\d{1,2}/\d{1,2}/\d{2,4}',  # MM/DD/YYYY or MM/DD/YY
        r'\d{1,2}-\d{1,2}-\d{2,4}',  # MM-DD-YYYY
        r'(\b\d{1,2}\s(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s\d{4}\b)',  # 15 Jan 2024
    ]
    
    for pattern in date_patterns:
        dates = re.findall(pattern, post_content, re.IGNORECASE)
        entities['dates'].extend(dates)
    
    # Extract places (campus locations)
    content_lower = post_content.lower()
    for location in CAMPUS_LOCATIONS:
        if location in content_lower:
            entities['places'].append(location.title())
    
    # Simple people extraction (capitalized words that might be names)
    words = post_content.split()
    for i, word in enumerate(words):
        # Basic heuristic: capitalized word not at sentence start, followed by another capitalized word
        if (word.istitle() and len(word) > 2 and 
            i > 0 and not words[i-1].endswith(('.', '!', '?'))):
            entities['people'].append(word)
    
    # Remove duplicates
    entities['people'] = list(set(entities['people']))
    entities['places'] = list(set(entities['places']))
    entities['dates'] = list(set(entities['dates']))
    
    return entities
