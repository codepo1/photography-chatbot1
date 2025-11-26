from django.contrib import admin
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
        name_keywords = ['my name is', 'i\'m called', 'i am called', 'call me']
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
            return JsonResponse({'response': 'Oh dear, I seem to have encountered a little glitch. Could you try asking your question again? I\'m excited to help!'})
    
    return JsonResponse({'error': 'Invalid request'})

urlpatterns = [
    path('admin/', admin.site.urls),
    path('chat/', chat_api),
    path('', home),
]
