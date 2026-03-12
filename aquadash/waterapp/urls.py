from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', views.index, name='home'),  # Ensure there's a comma here
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('donation/', views.donation, name='donation'),
    path('donation/thankyou/', views.thank_you, name='thank_you'),
    path('contact/', views.contact_view, name='contact'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # Forum
    path('forum/', views.forum, name='forum'),
    path('forum/new/', views.new_forum_post, name='new_forum_post'),
    path('forum/<int:post_id>/', views.forum_post_detail, name='forum_post_detail'),

    # Services
    path('purification-guide/', views.purification_guide, name='purification_guide'),
    path('rainwater-harvesting/', views.rainwater_harvesting, name='rainwater_harvesting'),

    # Mapping / Water Sources
    path('water-map/', views.water_map, name='water_map'),
    path('save-water-source/', views.save_water_source, name='save_water_source'),

    # Signup
    path('signup/citizen/', views.citizen_signup, name='citizen_signup'),
    path('signup/ngo/', views.ngo_signup, name='ngo_signup'),

    # Role-based dashboards
    path('dashboard/citizen/', views.citizen_dashboard, name='citizen_dashboard'),
    path('dashboard/ngo/', views.ngo_dashboard, name='ngo_dashboard'),

    # Login
    path('login/', auth_views.LoginView.as_view(), name='login'),

    # Logout
    path('logout/', LogoutView.as_view(next_page='home'), name='logout'),

    path('accounts/profile/', views.profile, name='profile'),  # Add this line
]
