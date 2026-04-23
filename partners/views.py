from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from functools import wraps
from .models import Partner, Hotel, Restaurant, Coffee, Agency
from locations.models import City


def partner_required(view_func):
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        if request.user.role != 'partner' or not hasattr(request.user, 'partner'):
            messages.error(request, 'Access restricted to Partner accounts.')
            return redirect('core:home')
        return view_func(request, *args, **kwargs)
    return wrapper


def partner_list(request):
    partner_type = request.GET.get('type', '')
    partners = Partner.objects.filter(is_approved=True)
    if partner_type:
        partners = partners.filter(partner_type=partner_type)
    cities = City.objects.all()
    return render(request, 'partners/list.html', {
        'partners': partners, 'cities': cities, 'partner_type': partner_type
    })


def partner_detail(request, pk):
    partner = get_object_or_404(Partner, pk=pk, is_approved=True)
    from posts.models import Post
    from reviews.models import Rating
    posts = Post.objects.filter(author=partner.user).order_by('-created_at')
    ratings = Rating.objects.filter(partner=partner)
    user_rating = None
    if request.user.is_authenticated:
        user_rating = ratings.filter(user=request.user).first()
    return render(request, 'partners/detail.html', {
        'partner': partner, 'posts': posts,
        'ratings': ratings, 'user_rating': user_rating,
    })


@partner_required
def partner_dashboard(request):
    partner = request.user.partner
    from posts.models import Post
    from booking.models import Booking, BookingRequest
    posts = Post.objects.filter(author=request.user).order_by('-created_at')
    bookings = (
        Booking.objects.filter(hotel=partner.hotel).order_by('-created_at')
        if partner.partner_type == 'hotel' and hasattr(partner, 'hotel') else []
    )
    requests = (
        BookingRequest.objects.filter(agency=partner.agency).order_by('-created_at')
        if partner.partner_type == 'agency' and hasattr(partner, 'agency') else []
    )
    return render(request, 'partners/dashboard.html', {
        'partner': partner, 'posts': posts,
        'bookings': bookings, 'requests': requests,
    })


@partner_required
def update_partner_profile(request):
    partner = request.user.partner
    if request.method == 'POST':
        partner.phone = request.POST.get('phone', partner.phone)
        partner.description = request.POST.get('description', partner.description)
        if request.FILES.get('profile_photo'):
            partner.profile_photo = request.FILES['profile_photo']
        partner.save()
        city_id = request.POST.get('city')
        if city_id:
            city = City.objects.filter(pk=city_id).first()
            for attr in ('hotel', 'restaurant', 'coffee'):
                obj = getattr(partner, attr, None)
                if obj:
                    obj.city = city
                    obj.save()
                    break
        messages.success(request, 'Profile updated!')
        return redirect('partners:dashboard')
    cities = City.objects.all()
    return render(request, 'partners/update_profile.html', {
        'partner': partner, 'cities': cities
    })
