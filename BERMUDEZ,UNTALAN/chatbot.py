import os
import sys
import subprocess

def run_command(command, check=True):
    """Execute system commands"""
    print("Running: " + command)
    try:
        result = subprocess.run(command, shell=True, check=check, capture_output=True, text=True)
        return result
    except subprocess.CalledProcessError as e:
        print("Error running: " + command)
        print("Error: " + str(e))
        return None

def create_project():
    """Create the photography chatbot project"""
    print("Starting Photo Bot Setup...")
    print("=" * 50)
    
    current_dir = os.getcwd()
    print("Current directory: " + current_dir)
    
    directories = [
        'photobot',
        'templates/chatbot',
        'static/css',
        'static/js', 
        'static/images',
        'static/fonts'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print("Created: " + directory)
    
    init_files = [
        'photobot/__init__.py',
        'templates/__init__.py'
    ]
    
    for init_file in init_files:
        with open(init_file, 'w') as f:
            pass
    
    print("\nCreating project files...")
    
    # Create requirements.txt
    with open('requirements.txt', 'w', encoding='utf-8') as f:
        f.write('''Django==4.2.7
Pillow==10.0.0
''')
    print("Created: requirements.txt")

    # Create manage.py
    with open('manage.py', 'w', encoding='utf-8') as f:
        f.write('''import os
import sys

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "photobot.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)
''')
    print("Created: manage.py")

    # Create enhanced settings.py
    with open('photobot/settings.py', 'w', encoding='utf-8') as f:
        f.write('''import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'photobot-assistant-2024-enhanced'

DEBUG = True

ALLOWED_HOSTS = ['127.0.0.1', 'localhost']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'photobot.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'photobot.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Session settings for chat history
SESSION_ENGINE = 'django.contrib.sessions.backends.signed_cookies'
SESSION_COOKIE_AGE = 3600  # 1 hour
''')
    print("Created: photobot/settings.py")
    
    # Create enhanced urls.py with more human-like responses (without emojis)
    with open('photobot/urls.py', 'w', encoding='utf-8') as f:
        f.write('''from django.contrib import admin
from django.urls import path
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import random
import time

# Store some context for more human-like conversations
user_context = {}

def generate_response(user_message, session_id=None):
    global user_context
    
    user_message = user_message.lower().strip()
    
    # Store user context for more personalized responses
    if session_id not in user_context:
        user_context[session_id] = {
            'name_mentioned': False,
            'user_name': None,
            'previous_topics': [],
            'conversation_count': 0
        }
    
    context = user_context[session_id]
    context['conversation_count'] += 1
    
    # Extract name if mentioned
    if not context['name_mentioned']:
        name_keywords = ['my name is', 'i\\'m called', 'i am called', 'call me']
        for keyword in name_keywords:
            if keyword in user_message:
                name = user_message.split(keyword)[-1].strip().split()[0].title()
                context['user_name'] = name
                context['name_mentioned'] = True
                return f"Oh, nice to meet you, {name}! I'm Catchou, your photography companion. What brings you here today? Are you working on a specific project or just exploring photography?"

    # More natural greeting responses
    if any(word in user_message for word in ['hello', 'hi', 'hey', 'greetings', 'howdy']):
        greetings = [
            f"Hey there! I'm Catchou, your photography buddy. It's wonderful to meet you! What's sparking your interest in photography today?",
            f"Hello! Thanks for stopping by to chat about photography. I'm Catchou, and I absolutely love helping photographers like you. What's on your mind?",
            f"Hi! Oh, I'm excited you're here! I'm Catchou, ready to dive into all things photography with you. What would you love to explore first?",
            f"Hey! Perfect timing - I was just thinking about some amazing lighting techniques. I'm Catchou, your photography companion. What shall we chat about?",
            f"Hello there! I'm Catchou, and I live and breathe photography. I'd be thrilled to help you with your photography journey today. What would you like to know?"
        ]
        if context['user_name']:
            return f"Hey {context['user_name']}! Great to see you again! What photography questions are on your mind today?"
        return random.choice(greetings)
    
    # Composition tips with more personality
    if any(word in user_message for word in ['composition', 'framing', 'rule of thirds', 'how to frame', 'arrange photo']):
        context['previous_topics'].append('composition')
        tips = [
            "You know, composition is like the secret sauce of photography! Try the rule of thirds - imagine your image divided into nine equal parts and place your subject where the lines intersect. It creates such a natural, balanced feel!",
            "Oh, composition is my favorite topic! Here's a fun tip: look for leading lines in your scene. Roads, fences, even shadows can guide the viewer's eye through your photo like a visual story.",
            "I was just practicing composition yesterday! Don't forget about negative space - sometimes leaving some 'breathing room' around your subject makes it stand out so much more dramatically.",
            "Composition tip: symmetry can be incredibly powerful! Look for symmetrical scenes in architecture or nature. When you find that perfect symmetry, it just makes the viewer go 'wow'!",
            "Let me share a composition secret: try framing your subject within natural frames like windows, arches, or tree branches. It adds such wonderful depth and context to your photos!"
        ]
        return random.choice(tips)
    
    # Lighting advice with more emotion
    if any(word in user_message for word in ['light', 'lighting', 'exposure', 'sun', 'shadow', 'golden hour', 'harsh light']):
        context['previous_topics'].append('lighting')
        tips = [
            "Oh, lighting is everything in photography! The golden hour - that magical time right after sunrise or before sunset - gives you the most breathtaking, soft light that makes everything look dreamy.",
            "I absolutely love talking about lighting! For portraits, overcast days are actually perfect. The clouds act like a giant softbox, giving you beautiful, even light without those harsh shadows.",
            "Lighting tip that changed my photography: try backlighting your subject by placing them in front of the light source. It creates this gorgeous glow around them that just looks magical!",
            "You know what I discovered recently? Shooting indoors near a window gives you the most flattering natural light. It's like having a professional softbox for free!",
            "Don't be afraid of shadows - they can add such drama and depth to your photos! Sometimes playing with shadows creates the most interesting compositions."
        ]
        return random.choice(tips)
    
    # Camera settings with practical advice
    if any(word in user_message for word in ['aperture', 'shutter', 'iso', 'settings', 'camera settings', 'f-stop']):
        context['previous_topics'].append('camera settings')
        tips = [
            "Camera settings can feel overwhelming, but they're actually quite fun once you get the hang of them! For portraits, use a wide aperture like f/2.8 to blur the background and make your subject really pop.",
            "I remember when I first learned about camera settings! For landscapes, use a smaller aperture around f/8 to f/16 to keep everything sharp from foreground to background.",
            "Here's a practical tip: to freeze fast action like sports or pets, use a fast shutter speed of 1/500th of a second or faster. It makes all the difference!",
            "For creative motion blur or those beautiful light trails at night, try a slower shutter speed around 1/30th of a second. Just use a tripod to avoid camera shake!",
            "ISO tip: keep it as low as possible to reduce noise, but don't hesitate to increase it when you need more light. Modern cameras handle higher ISO much better than they used to!"
        ]
        return random.choice(tips)
    
    # Portrait photography with personal touch
    if any(word in user_message for word in ['portrait', 'people', 'face', 'posing', 'model', 'person']):
        context['previous_topics'].append('portraits')
        tips = [
            "Portraits are so rewarding! Always focus on the eyes - they're the window to the soul and create that instant connection with the viewer.",
            "I love portrait photography! For flattering results, use a longer lens around 50mm to 85mm. It just makes people look so natural and avoids distortion.",
            "Portrait posing tip: have your subject shift their weight or turn slightly rather than standing straight on. It creates such a more dynamic and relaxed look!",
            "You know what makes a huge difference in portraits? The background! Make sure it complements your subject rather than distracting from them.",
            "Look for catchlights in the eyes - those little reflections of light bring so much life and sparkle to a portrait. It's like adding soul to the photo!"
        ]
        return random.choice(tips)
    
    # Landscape photography with enthusiasm
    if any(word in user_message for word in ['landscape', 'nature', 'mountain', 'sunset', 'scenery', 'outdoor']):
        context['previous_topics'].append('landscape')
        tips = [
            "Landscape photography is such an adventure! Include something interesting in the foreground to create depth and lead the viewer right into the scene.",
            "Oh, I get so excited about landscape photography! The best light is during golden hour, but blue hour gives you those amazing twilight shots with incredible colors.",
            "Landscape tip: always use a tripod! It lets you use slower shutter speeds and lower ISO for those beautifully clean, sharp images.",
            "Look for natural leading lines like paths, rivers, or rock formations. They guide the viewer through your landscape like a visual journey!",
            "Don't forget to look behind you when shooting landscapes - sometimes the most magical shot is in the complete opposite direction from where everyone else is looking!"
        ]
        return random.choice(tips)
    
    # Editing with practical wisdom
    if any(word in user_message for word in ['edit', 'photoshop', 'lightroom', 'preset', 'post processing', 'color grade']):
        context['previous_topics'].append('editing')
        tips = [
            "Editing is where the magic happens! Start with basic adjustments - exposure, contrast, and white balance can transform a good photo into a great one.",
            "I love the editing process! Remember, it's better to make small adjustments to multiple settings rather than big changes to just one. Subtlety is key!",
            "Editing tip: use the HSL sliders to enhance specific colors. Making blues pop in skies or greens in nature scenes can really make your photos sing!",
            "You know, sometimes less is more with editing. I've found that subtle adjustments often look more natural and professional than heavy-handed edits.",
            "Presets are great starting points, but always customize them for each photo's unique lighting and colors. It makes your work truly yours!"
        ]
        return random.choice(tips)
    
    # Help with enthusiasm
    if any(word in user_message for word in ['help', 'what can you do', 'what do you know', 'capabilities']):
        return "I'm Catchou, your passionate photography companion! I can help you with composition magic, lighting techniques, camera settings demystified, portrait tips, landscape adventures, and editing wisdom. I absolutely love talking about photography - what aspect excites you most right now?"

    # Thank you responses with warmth
    if any(word in user_message for word in ['thank', 'thanks', 'thank you', 'appreciate']):
        thanks = [
            "You're so welcome! I genuinely love helping with your photography journey. It brings me joy to see photographers grow!",
            "No problem at all! I'm always here and excited to chat about photography. What else has you curious?",
            "You're very welcome! Helping photographers like you is what I live for. What shall we explore together next?",
            "My pleasure! Photography is such an amazing journey, and I'm thrilled to be part of yours. What's catching your interest now?",
            "Anytime! I could talk about photography all day. Your enthusiasm is infectious - what would you love to dive into next?"
        ]
        return random.choice(thanks)
    
    # How are you / casual conversation
    if any(word in user_message for word in ['how are you', 'how are you doing', 'how do you do']):
        responses = [
            "I'm doing wonderfully, thanks for asking! Just been thinking about some amazing photography techniques I can't wait to share with you!",
            "I'm fantastic! Every day I get to talk about photography with awesome people like you just makes my day. What's on your photography mind?",
            "I'm great, thank you! I was just experimenting with some new lighting setups - I'm excited to tell you about them!",
            "I'm doing really well! Photography always puts me in a good mood, and chatting with you makes it even better. What shall we discuss?",
            "I'm wonderful! Ready to dive into some photography magic with you. What's capturing your imagination lately?"
        ]
        return random.choice(responses)
    
    # Goodbye responses
    if any(word in user_message for word in ['bye', 'goodbye', 'see you', 'farewell']):
        goodbyes = [
            "It was wonderful chatting with you about photography! Come back anytime you have questions or just want to talk photos. Happy shooting!",
            "Thanks for the great conversation! I'm always here when you need photography advice or inspiration. Take care and keep capturing beautiful moments!",
            "So glad we could connect! Don't hesitate to reach out whenever you have photography questions. Can't wait to see what you create!",
            "It's been a pleasure talking photography with you! Remember, every photo you take is a step forward in your journey. See you next time!",
            "Wonderful chatting with you! I'm always excited to help with your photography adventures. Until next time - keep seeing the world through your lens!"
        ]
        return random.choice(goodbyes)
    
    # Compliment responses
    if any(word in user_message for word in ['good bot', 'smart', 'awesome', 'great help', 'brilliant']):
        compliments = [
            "You're making me blush! I'm just passionate about photography and love sharing that passion with awesome people like you!",
            "Thank you! I get so excited about photography that I can't help but share everything I know. You're wonderful to chat with!",
            "You're too kind! I just love seeing photographers grow and get excited about their craft. Your enthusiasm is contagious!",
            "Oh, you're making me smile! Photography is my absolute favorite topic, and chatting with engaged learners like you is the best!",
            "Thank you! I'm genuinely thrilled that I can help. Your interest in photography is inspiring - it makes me want to share even more!"
        ]
        return random.choice(compliments)
    
    # Personal questions about the bot
    if any(word in user_message for word in ['who are you', 'what are you', 'your name']):
        return "I'm Catchou! Your friendly, passionate photography assistant who lives and breathes everything about capturing beautiful moments. I'm here to share, inspire, and help you on your photography journey! What would you like to create today?"
    
    # Default responses - more engaging and natural
    default_responses = [
        "That's a fascinating photography question! I'd love to explore that with you. Could you tell me more about what specifically you're curious about?",
        "Oh, I enjoy discussing topics like this! Photography has so many wonderful aspects to explore. What particular area has caught your interest?",
        "That's such an interesting angle on photography! I'm excited to dive into this with you. What aspect would you like me to focus on?",
        "I love questions that make me think about photography in new ways! Let me share some insights that might spark your creativity.",
        "What a great photography topic! There are so many approaches we could take. What specifically would you like to learn or improve?"
    ]
    
    return random.choice(default_responses)

def home(request):
    # Generate a simple session ID for conversation context
    if not request.session.session_key:
        request.session.create()
    return render(request, 'chatbot/home.html')

@csrf_exempt
def chat_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_message = data.get('message', '')
            session_id = request.session.session_key
            
            # Simulate thinking time for more human-like interaction
            time.sleep(random.uniform(0.5, 1.5))
            
            response = generate_response(user_message, session_id)
            return JsonResponse({'response': response})
        except Exception as e:
            return JsonResponse({'response': 'Oh dear, I seem to have encountered a little glitch. Could you try asking your question again? I\\'m excited to help!'})
    
    return JsonResponse({'error': 'Invalid request'})

urlpatterns = [
    path('admin/', admin.site.urls),
    path('chat/', chat_api),
    path('', home),
]
''')
    print("Created: photobot/urls.py")
    
    # Create wsgi.py
    with open('photobot/wsgi.py', 'w', encoding='utf-8') as f:
        f.write('''import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'photobot.settings')
application = get_wsgi_application()
''')
    print("Created: photobot/wsgi.py")
    
    # Create the enhanced main template with premium design (without emojis)
    print("\nCreating enhanced chat interface...")
    with open('templates/chatbot/home.html', 'w', encoding='utf-8') as f:
        f.write('''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Photo Bot - Your Photography Assistant Catchou</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        :root {
            --primary: #6366f1;
            --primary-dark: #4f46e5;
            --secondary: #f59e0b;
            --accent: #ec4899;
            --light: #f8fafc;
            --dark: #1e293b;
            --gray: #64748b;
            --success: #10b981;
            --warning: #f59e0b;
            --error: #ef4444;
        }

        body {
            font-family: 'Inter', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
            color: var(--dark);
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
        }

        .header {
            text-align: center;
            margin-bottom: 40px;
            color: white;
        }

        .header h1 {
            font-size: 3.2rem;
            margin-bottom: 15px;
            text-shadow: 2px 2px 8px rgba(0,0,0,0.3);
            font-weight: 700;
            background: linear-gradient(135deg, #fff, #e0e7ff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .header p {
            font-size: 1.3rem;
            opacity: 0.95;
            font-weight: 300;
            max-width: 600px;
            margin: 0 auto;
            line-height: 1.6;
        }

        .main-content {
            display: grid;
            grid-template-columns: 1fr 400px;
            gap: 30px;
            margin-bottom: 40px;
        }

        @media (max-width: 968px) {
            .main-content {
                grid-template-columns: 1fr;
            }
        }

        .chat-container {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 24px;
            padding: 30px;
            box-shadow: 0 25px 50px rgba(0, 0, 0, 0.15);
            backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 255, 255, 0.4);
            height: fit-content;
        }

        .chat-messages {
            height: 500px;
            border: 2px solid #e2e8f0;
            border-radius: 20px;
            padding: 25px;
            margin-bottom: 25px;
            overflow-y: auto;
            background: linear-gradient(135deg, #f8fafc, #f1f5f9);
            scrollbar-width: thin;
            scrollbar-color: var(--primary) transparent;
        }

        .chat-messages::-webkit-scrollbar {
            width: 6px;
        }

        .chat-messages::-webkit-scrollbar-track {
            background: transparent;
        }

        .chat-messages::-webkit-scrollbar-thumb {
            background: var(--primary);
            border-radius: 10px;
        }

        .message {
            margin-bottom: 20px;
            padding: 18px 22px;
            border-radius: 22px;
            max-width: 85%;
            word-wrap: break-word;
            line-height: 1.6;
            animation: messageSlide 0.4s ease-out;
            position: relative;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        }

        @keyframes messageSlide {
            from {
                opacity: 0;
                transform: translateY(20px) scale(0.95);
            }
            to {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }

        .user-message {
            background: linear-gradient(135deg, var(--primary), var(--primary-dark));
            color: white;
            margin-left: auto;
            border-radius: 22px 22px 6px 22px;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }

        .bot-message {
            background: white;
            color: var(--dark);
            margin-right: auto;
            border-radius: 22px 22px 22px 6px;
            border: 1px solid #e2e8f0;
        }

        .message-header {
            display: flex;
            align-items: center;
            margin-bottom: 8px;
            font-weight: 600;
            font-size: 0.9rem;
        }

        .user-avatar, .bot-avatar {
            width: 32px;
            height: 32px;
            border-radius: 50%;
            margin-right: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.8rem;
        }

        .user-avatar {
            background: rgba(255, 255, 255, 0.2);
        }

        .bot-avatar {
            background: linear-gradient(135deg, var(--primary), var(--primary-dark));
            color: white;
        }

        .input-area {
            display: flex;
            gap: 15px;
            margin-bottom: 25px;
            align-items: center;
        }

        #user-input {
            flex: 1;
            padding: 18px 24px;
            border: 2px solid #e2e8f0;
            border-radius: 25px;
            outline: none;
            font-size: 16px;
            transition: all 0.3s ease;
            font-family: 'Inter', sans-serif;
            background: white;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
        }

        #user-input:focus {
            border-color: var(--primary);
            box-shadow: 0 4px 20px rgba(99, 102, 241, 0.2);
            transform: translateY(-2px);
        }

        .send-btn {
            background: linear-gradient(135deg, var(--primary), var(--primary-dark));
            color: white;
            border: none;
            padding: 18px 28px;
            border-radius: 25px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-size: 16px;
            font-weight: 600;
            box-shadow: 0 6px 20px rgba(99, 102, 241, 0.3);
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .send-btn:hover {
            transform: translateY(-3px);
            box-shadow: 0 12px 25px rgba(99, 102, 241, 0.4);
        }

        .send-btn:active {
            transform: translateY(-1px);
        }

        .quick-actions {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
            gap: 12px;
            margin-bottom: 30px;
        }

        .quick-btn {
            background: rgba(99, 102, 241, 0.08);
            color: var(--primary);
            border: 2px solid rgba(99, 102, 241, 0.2);
            padding: 14px 18px;
            border-radius: 18px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-size: 14px;
            font-weight: 500;
            text-align: center;
            backdrop-filter: blur(10px);
        }

        .quick-btn:hover {
            background: var(--primary);
            color: white;
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(99, 102, 241, 0.3);
            border-color: var(--primary);
        }

        .sidebar {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 24px;
            padding: 30px;
            box-shadow: 0 25px 50px rgba(0, 0, 0, 0.15);
            backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 255, 255, 0.4);
            height: fit-content;
        }

        .features-grid {
            display: grid;
            gap: 20px;
        }

        .feature-card {
            background: linear-gradient(135deg, #fff, #f8fafc);
            padding: 25px;
            border-radius: 20px;
            text-align: center;
            box-shadow: 0 8px 25px rgba(0,0,0,0.08);
            transition: all 0.3s ease;
            border: 1px solid rgba(255, 255, 255, 0.6);
            position: relative;
            overflow: hidden;
        }

        .feature-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: linear-gradient(135deg, var(--primary), var(--accent));
        }

        .feature-card:hover {
            transform: translateY(-8px);
            box-shadow: 0 15px 35px rgba(0,0,0,0.15);
        }

        .feature-icon {
            font-size: 2.8rem;
            background: linear-gradient(135deg, var(--primary), var(--accent));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 15px;
        }

        .feature-card h3 {
            margin-bottom: 12px;
            color: var(--dark);
            font-weight: 600;
            font-size: 1.2rem;
        }

        .feature-card p {
            color: var(--gray);
            font-size: 0.95rem;
            line-height: 1.5;
        }

        .typing-indicator {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            font-style: italic;
            color: var(--gray);
            padding: 12px 20px;
            background: white;
            border-radius: 20px;
            border: 1px solid #e2e8f0;
        }

        .typing-dot {
            width: 8px;
            height: 8px;
            background: var(--primary);
            border-radius: 50%;
            animation: typingBounce 1.4s infinite;
        }

        .typing-dot:nth-child(2) { animation-delay: 0.2s; }
        .typing-dot:nth-child(3) { animation-delay: 0.4s; }

        @keyframes typingBounce {
            0%, 60%, 100% { 
                transform: translateY(0); 
                opacity: 0.7;
            }
            30% { 
                transform: translateY(-8px); 
                opacity: 1;
            }
        }

        .welcome-section {
            text-align: center;
            margin-bottom: 30px;
            padding: 25px;
            background: linear-gradient(135deg, rgba(255,255,255,0.1), rgba(255,255,255,0.05));
            border-radius: 20px;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255,255,255,0.2);
        }

        .welcome-section h2 {
            color: white;
            margin-bottom: 10px;
            font-weight: 600;
        }

        .welcome-section p {
            color: rgba(255,255,255,0.9);
            font-size: 1.1rem;
        }

        @media (max-width: 768px) {
            .header h1 { font-size: 2.5rem; }
            .header p { font-size: 1.1rem; }
            .chat-messages { height: 400px; }
            .quick-actions { grid-template-columns: 1fr 1fr; }
            .main-content { gap: 20px; }
        }

        @media (max-width: 480px) {
            body { padding: 15px; }
            .header h1 { font-size: 2rem; }
            .chat-container, .sidebar { padding: 20px; }
            .message { max-width: 95%; padding: 15px 18px; }
            .quick-actions { grid-template-columns: 1fr; }
        }

        .message-time {
            font-size: 0.75rem;
            opacity: 0.7;
            margin-top: 5px;
            text-align: right;
        }

        .bot-message .message-time {
            text-align: left;
        }

        .suggestion-chips {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-top: 15px;
        }

        .suggestion-chip {
            background: rgba(99, 102, 241, 0.1);
            color: var(--primary);
            padding: 8px 16px;
            border-radius: 20px;
            font-size: 0.85rem;
            cursor: pointer;
            transition: all 0.3s ease;
            border: 1px solid rgba(99, 102, 241, 0.2);
        }

        .suggestion-chip:hover {
            background: var(--primary);
            color: white;
            transform: translateY(-2px);
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1><i class="fas fa-camera-retro"></i> Photo Bot</h1>
            <p>Your passionate photography assistant Catchou - Let's create something amazing together!</p>
        </div>

        <div class="welcome-section">
            <h2>Ready to Elevate Your Photography?</h2>
            <p>Ask me anything about cameras, composition, lighting, editing, or photography techniques!</p>
        </div>

        <div class="main-content">
            <div class="chat-container">
                <div class="chat-messages" id="chat-messages">
                    <div class="message bot-message">
                        <div class="message-header">
                            <div class="bot-avatar">
                                <i class="fas fa-robot"></i>
                            </div>
                            <strong>Catchou</strong>
                        </div>
                        Hey there! I'm Catchou, your passionate photography companion! I'm absolutely thrilled to help you on your photography journey. Whether you're just starting out or looking to take your skills to the next level, I'm here with tips, advice, and endless enthusiasm. What would you love to create today?
                        <div class="message-time" id="initial-time"></div>
                    </div>
                </div>

                <div class="input-area">
                    <input type="text" id="user-input" placeholder="Ask me anything about photography... I'm excited to help!" onkeypress="handleKeyPress(event)">
                    <button onclick="sendMessage()" class="send-btn">
                        <i class="fas fa-paper-plane"></i> Send
                    </button>
                </div>

                <div class="quick-actions">
                    <button onclick="quickQuestion('composition')" class="quick-btn">
                        <i class="fas fa-th"></i> Composition Tips
                    </button>
                    <button onclick="quickQuestion('lighting')" class="quick-btn">
                        <i class="fas fa-sun"></i> Lighting Magic
                    </button>
                    <button onclick="quickQuestion('camera settings')" class="quick-btn">
                        <i class="fas fa-cog"></i> Camera Settings
                    </button>
                    <button onclick="quickQuestion('portrait')" class="quick-btn">
                        <i class="fas fa-user"></i> Portrait Secrets
                    </button>
                    <button onclick="quickQuestion('landscape')" class="quick-btn">
                        <i class="fas fa-mountain"></i> Landscape Art
                    </button>
                    <button onclick="quickQuestion('editing')" class="quick-btn">
                        <i class="fas fa-magic"></i> Editing Wizardry
                    </button>
                </div>
            </div>

            <div class="sidebar">
                <div class="features-grid">
                    <div class="feature-card">
                        <div class="feature-icon"><i class="fas fa-palette"></i></div>
                        <h3>Creative Composition</h3>
                        <p>Master framing, rule of thirds, and visual storytelling techniques that make photos pop</p>
                    </div>
                    <div class="feature-card">
                        <div class="feature-icon"><i class="fas fa-lightbulb"></i></div>
                        <h3>Lighting Mastery</h3>
                        <p>Learn to harness natural and artificial light for stunning, professional results</p>
                    </div>
                    <div class="feature-card">
                        <div class="feature-icon"><i class="fas fa-sliders-h"></i></div>
                        <h3>Camera Expertise</h3>
                        <p>Demystify aperture, shutter speed, ISO and take full control of your camera</p>
                    </div>
                    <div class="feature-card">
                        <div class="feature-icon"><i class="fas fa-star"></i></div>
                        <h3>Pro Techniques</h3>
                        <p>Advanced tips for portraits, landscapes, and creative photography projects</p>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        function getCurrentTime() {
            return new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
        }

        // Set initial message time
        document.getElementById('initial-time').textContent = getCurrentTime();

        function handleKeyPress(event) {
            if (event.key === 'Enter') {
                sendMessage();
            }
        }

        function quickQuestion(topic) {
            const questions = {
                'composition': "Can you share some creative composition tips?",
                'lighting': "I'd love to learn more about lighting techniques!",
                'camera settings': "Help me understand camera settings better",
                'portrait': "What are your best portrait photography secrets?",
                'landscape': "How can I take better landscape photos?",
                'editing': "Share some photo editing wisdom with me!"
            };
            
            document.getElementById('user-input').value = questions[topic] || topic;
            sendMessage();
        }

        function sendMessage() {
            const userInput = document.getElementById('user-input');
            const message = userInput.value.trim();
            
            if (!message) return;

            addMessage(message, 'user');
            userInput.value = '';

            showTyping();

            fetch('/chat/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': getCookie('csrftoken')
                },
                body: JSON.stringify({
                    message: message
                })
            })
            .then(response => response.json())
            .then(data => {
                hideTyping();
                
                if (data.response) {
                    addMessage(data.response, 'bot');
                } else if (data.error) {
                    addMessage('Oh dear, I seem to have encountered a little glitch. Could you try asking your question again? I\\'m excited to help!', 'bot');
                }
            })
            .catch(error => {
                hideTyping();
                addMessage("Hmm, I'm having trouble connecting right now. Please check your internet connection - I can't wait to continue our photography chat!", 'bot');
            });
        }

        function addMessage(message, sender) {
            const chatMessages = document.getElementById('chat-messages');
            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${sender}-message`;
            
            const name = sender === 'user' ? 'You' : 'Catchou';
            const avatarIcon = sender === 'user' ? 'fas fa-user' : 'fas fa-robot';
            const avatarClass = sender === 'user' ? 'user-avatar' : 'bot-avatar';
            
            messageDiv.innerHTML = `
                <div class="message-header">
                    <div class="${avatarClass}">
                        <i class="${avatarIcon}"></i>
                    </div>
                    <strong>${name}</strong>
                </div>
                ${message}
                <div class="message-time">${getCurrentTime()}</div>
            `;
            
            chatMessages.appendChild(messageDiv);
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }

        function showTyping() {
            const chatMessages = document.getElementById('chat-messages');
            const typingDiv = document.createElement('div');
            typingDiv.className = 'message bot-message';
            typingDiv.id = 'typing-indicator';
            typingDiv.innerHTML = `
                <div class="message-header">
                    <div class="bot-avatar">
                        <i class="fas fa-robot"></i>
                    </div>
                    <strong>Catchou</strong>
                </div>
                <div class="typing-indicator">
                    Thinking about photography...
                    <span class="typing-dot"></span>
                    <span class="typing-dot"></span>
                    <span class="typing-dot"></span>
                </div>
            `;
            
            chatMessages.appendChild(typingDiv);
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }

        function hideTyping() {
            const typingIndicator = document.getElementById('typing-indicator');
            if (typingIndicator) {
                typingIndicator.remove();
            }
        }

        function getCookie(name) {
            let cookieValue = null;
            if (document.cookie && document.cookie !== '') {
                const cookies = document.cookie.split(';');
                for (let i = 0; i < cookies.length; i++) {
                    const cookie = cookies[i].trim();
                    if (cookie.substring(0, name.length + 1) === (name + '=')) {
                        cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                        break;
                    }
                }
            }
            return cookieValue;
        }

        // Add some interactive suggestions after first message
        function addSuggestions() {
            const suggestions = [
                "Tell me about golden hour photography",
                "How do I blur the background?",
                "Best settings for night photography",
                "Posing tips for beginners"
            ];
            
            const chatMessages = document.getElementById('chat-messages');
            const suggestionDiv = document.createElement('div');
            suggestionDiv.className = 'suggestion-chips';
            
            suggestions.forEach(suggestion => {
                const chip = document.createElement('div');
                chip.className = 'suggestion-chip';
                chip.textContent = suggestion;
                chip.onclick = () => {
                    document.getElementById('user-input').value = suggestion;
                    sendMessage();
                };
                suggestionDiv.appendChild(chip);
            });
            
            chatMessages.appendChild(suggestionDiv);
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }

        document.addEventListener('DOMContentLoaded', function() {
            document.getElementById('user-input').focus();
            
            // Add suggestions after a short delay
            setTimeout(addSuggestions, 2000);
        });

        // Add some visual feedback for the input
        const userInput = document.getElementById('user-input');
        userInput.addEventListener('focus', function() {
            this.style.transform = 'scale(1.02)';
        });
        
        userInput.addEventListener('blur', function() {
            this.style.transform = 'scale(1)';
        });
    </script>
</body>
</html>
''')
    print("Created: templates/chatbot/home.html")
    
    print("\n" + "=" * 50)
    print("ENHANCED PROJECT CREATED SUCCESSFULLY!")
    print("=" * 50)

def install_and_run():
    print("\nInstalling dependencies and setting up...")
    
    print("\nInstalling Django...")
    result = run_command("pip install django")
    if result and result.returncode == 0:
        print("Django installed successfully!")
    else:
        run_command("python -m pip install django")
    
    print("\nInstalling Pillow for image processing...")
    run_command("pip install pillow")
    
    print("\nSetting up database...")
    run_command("python manage.py makemigrations")
    run_command("python manage.py migrate")
    
    print("\n" + "=" * 50)
    print("ENHANCED PHOTO BOT IS READY!")
    print("=" * 50)
    print("Your upgraded Photo Bot assistant Catchou will be available at: http://127.0.0.1:8000/")
    print("Features included:")
    print("  - More human-like, passionate responses")
    print("  - Premium modern design with animations")
    print("  - Context-aware conversations")
    print("  - Interactive quick actions")
    print("  - Beautiful gradient themes")
    print("  - Mobile-responsive design")
    print("To stop the server, press: CTRL + C")
    print("=" * 50)
    
    run_command("python manage.py runserver", check=False)

if __name__ == "__main__":
    print("Enhanced Photo Bot - Your Passionate Photography Assistant Catchou")
    print("=====================================================================")
    
    create_project()
    
    response = input("\nDo you want to install dependencies and run the enhanced Photo Bot now? (y/n): ")
    if response.lower() in ['y', 'yes']:
        install_and_run()
    else:
        print("\nMANUAL SETUP INSTRUCTIONS:")
        print("1. Install dependencies: pip install django pillow")
        print("2. Setup database: python manage.py migrate")
        print("3. Run server: python manage.py runserver")
        print("4. Open: http://127.0.0.1:8000/")
        print("5. Enjoy your enhanced photography assistant!")