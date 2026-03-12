from django.shortcuts import render, redirect
from .forms import DonationForm, ForumPostForm, ForumReplyForm, CitizenSignUpForm, NGOSignUpForm
from .models import ForumPost, ForumReply, WaterSource, ContactMessage, User
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.contrib.auth.forms import AuthenticationForm    
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required  
from .decorators import role_required
import json

# Basic pages
def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')

def contact(request):
    return render(request, 'contact.html')

# Dashboard pages
@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

def thank_you(request):
    return render(request, 'thankyou.html')

# Donation form view
def donation(request):
    if request.method == 'POST':
        form = DonationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('thank_you')
    else:
        form = DonationForm()
    return render(request, 'donation.html', {'form': form})

# Additional service views
def purification_guide(request):
    return render(request, 'purification_guide.html')

def rainwater_harvesting(request):
    return render(request, 'rainwater_harvesting.html')

# Forum views
def forum(request):
    posts = ForumPost.objects.all().order_by('-created_at')
    return render(request, 'forum.html', {'posts': posts})

def new_forum_post(request):
    if request.method == 'POST':
        form = ForumPostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('forum')
    else:
        form = ForumPostForm()
    return render(request, 'new_forum_post.html', {'form': form})

def forum_post_detail(request, post_id):
    post = ForumPost.objects.get(id=post_id)
    replies = post.replies.all().order_by('created_at')

    if request.method == 'POST':
        form = ForumReplyForm(request.POST)
        if form.is_valid():
            reply = form.save(commit=False)
            reply.post = post
            reply.save()
            return redirect('forum_post_detail', post_id=post.id)
    else:
        form = ForumReplyForm()

    return render(request, 'forum_post_detail.html', {
        'post': post,
        'replies': replies,
        'form': form
    })

# 🌍 Water source mapping page - NGO only
@login_required(login_url='/login/')
def water_map(request):
    sources = WaterSource.objects.all()
    sources_data = [
        {
            'latitude': s.latitude,
            'longitude': s.longitude,
            'description': s.description,
            'source_type': s.get_source_type_display(),
            'water_quality': s.water_quality
        } for s in sources
    ]
    return render(request, 'water_map.html', {
        'sources_json': json.dumps(sources_data)
    })

# 💾 API to save water source via map click - NGO only
@csrf_exempt
@login_required
@role_required('ngo')  # This ensures only NGO users can access this view
def save_water_source(request):
    if request.method == 'POST':
        # Only process if the user is an NGO
        if request.user.role != 'ngo':
            return JsonResponse({'status': 'fail', 'message': 'You do not have permission to mark water sources.'}, status=403)

        # Process the data if the user is an NGO
        data = json.loads(request.body)
        lat = data.get('lat')
        lng = data.get('lng')
        description = data.get('description', '')
        source_type = data.get('source_type', 'well')
        water_quality = data.get('water_quality', 'Unknown')

        if lat and lng:
            # Save the new water source
            WaterSource.objects.create(
                latitude=lat,
                longitude=lng,
                description=description,
                source_type=source_type,
                water_quality=water_quality
            )
            return JsonResponse({'status': 'success'})
        else:
            return JsonResponse({'status': 'fail', 'message': 'Invalid data.'}, status=400)

    return JsonResponse({'status': 'fail', 'message': 'Invalid request method.'}, status=400)

# Contact form handler
def contact_view(request):
    success = False
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        ContactMessage.objects.create(name=name, email=email, message=message)
        success = True
    return render(request, 'contact.html', {'success': success})

# Role-based signup
def citizen_signup(request):
    if request.method == 'POST':
        form = CitizenSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('citizen_dashboard')
    else:
        form = CitizenSignUpForm()
    return render(request, 'signup.html', {'form': form, 'role': 'Citizen'})

def ngo_signup(request):
    if request.method == 'POST':
        form = NGOSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('ngo_dashboard')
    else:
        form = NGOSignUpForm()
    return render(request, 'signup.html', {'form': form, 'role': 'NGO'})

# Login view with role-based redirect
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            next_url = request.GET.get('next', '/')
            if user.role == 'citizen':
                return redirect('citizen_dashboard')
            elif user.role == 'ngo':
                return redirect('ngo_dashboard')
            elif user.role == 'admin':
                return redirect('/admin/')
            else:
                return redirect(next_url)
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

# Logout view
def logout_view(request):
    logout(request)
    return redirect('home')

# Role-based dashboards
@login_required(login_url='/login/')
@role_required('ngo')
def ngo_dashboard(request):
    return render(request, 'ngo_dashboard.html')

@login_required
@role_required('citizen')
def citizen_dashboard(request):
    return render(request, 'citizen_dashboard.html')

@login_required
def profile(request):
    return render(request, 'profile.html')
