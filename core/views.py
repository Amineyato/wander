from django.shortcuts import render, get_object_or_404
from django.db.models import Count
from django.http import Http404
from posts.models import Post
from locations.models import City
from partners.models import Partner, Hotel, Restaurant, Coffee, Agency


def home(request):
    posts = list(Post.objects.all().order_by('-created_at')[:20])
    cities = list(City.objects.prefetch_related('places').all())
    top_hotels = (
        Hotel.objects.filter(partner__is_approved=True)
        .select_related('partner__user', 'city')
        .annotate(booking_count=Count('bookings'))
        .order_by('-rating_avg', '-booking_count')[:6]
    )
    restaurants = (
        Restaurant.objects.filter(partner__is_approved=True)
        .select_related('partner__user', 'city')
        .order_by('-rating_avg')[:12]
    )
    agencies = (
        Agency.objects.filter(partner__is_approved=True)
        .select_related('partner__user')
        .order_by('-rating_avg')[:6]
    )
    featured_partners = Partner.objects.filter(is_approved=True).order_by('?')[:6]
    return render(request, 'core/home.html', {
        'posts': posts,
        'cities': cities,
        'top_hotels': top_hotels,
        'restaurants': restaurants,
        'agencies': agencies,
        'featured_partners': featured_partners,
    })


BUNDLE_CONFIG = {
    1: {
        'label': 'Bundle 01 · Essential',
        'title': 'City Starter Pack',
        'subtitle': 'Perfect 3-day city break — flight, hotel & a great restaurant.',
        'gradient': 'linear-gradient(135deg,#3b2f1e 0%,#c8612a 100%)',
        'duration': '3 days / 2 nights',
        'nights': '2',
        'includes': 'Flight + Hotel + Restaurant',
        'savings': '20% off',
        'flight_class': 'Economy',
        'flight_label': 'Return Flight (Economy)',
        'flight_desc': 'Return economy class flight to your destination. Includes 23 kg checked baggage and in-flight meal.',
        'room_type': 'Standard Room',
        'meal_plan': 'Breakfast included',
        'agency_plan': None,
        'price_flight': '189',
        'price_hotel': '180',
        'price_dining': '30',
        'price_coffee': None,
        'price_agency': None,
        'total_price': 'From $399 / person',
        'hotel_idx': 0, 'rest_idx': 0, 'coffee_idx': None, 'agency_idx': None,
    },
    2: {
        'label': 'Bundle 02 · Premium',
        'title': 'Full Experience',
        'subtitle': '5-day all-inclusive journey — business flight, top hotel, dining and a guided tour.',
        'gradient': 'linear-gradient(135deg,#1a2a1a 0%,#3d7a6b 100%)',
        'duration': '5 days / 4 nights',
        'nights': '4',
        'includes': 'Flight + Hotel + Restaurant + Agency',
        'savings': '30% off',
        'flight_class': 'Business',
        'flight_label': 'Return Flight (Business)',
        'flight_desc': 'Business class return flight with lie-flat seats, premium dining, priority boarding and lounge access.',
        'room_type': 'Superior Room',
        'meal_plan': 'All meals included',
        'agency_plan': 'Guided tours + airport transfers',
        'price_flight': '420',
        'price_hotel': '280',
        'price_dining': '60',
        'price_coffee': None,
        'price_agency': '80',
        'total_price': 'From $799 / person',
        'hotel_idx': 1, 'rest_idx': 1, 'coffee_idx': None, 'agency_idx': 0,
    },
    3: {
        'label': 'Bundle 03 · Luxury',
        'title': 'Ultimate Escape',
        'subtitle': '7-day luxury retreat — first class, suite hotel, fine dining, café pass and private guide.',
        'gradient': 'linear-gradient(135deg,#2a1a0a 0%,#c8612a 60%,#e07840 100%)',
        'duration': '7 days / 6 nights',
        'nights': '6',
        'includes': 'First Class + Suite + Restaurant + Café + Agency',
        'savings': '35% off',
        'flight_class': 'First Class',
        'flight_label': 'First Class Return Flight',
        'flight_desc': 'First class return flight with private suite, gourmet dining, dedicated concierge and VIP lounge access.',
        'room_type': 'Luxury Suite',
        'meal_plan': 'Full board + sommelier',
        'agency_plan': 'Private guide + concierge + transfers',
        'price_flight': '780',
        'price_hotel': '480',
        'price_dining': '120',
        'price_coffee': '45',
        'price_agency': '150',
        'total_price': 'From $1,499 / person',
        'hotel_idx': 2, 'rest_idx': 0, 'coffee_idx': 0, 'agency_idx': 0,
    },
}


def bundle_detail(request, bundle_id, hotel_pk):
    cfg = BUNDLE_CONFIG.get(bundle_id)
    if not cfg:
        raise Http404

    hotel = get_object_or_404(Hotel, pk=hotel_pk)
    rests_qs = list(Restaurant.objects.filter(partner__is_approved=True).select_related('partner__user').order_by('-rating_avg'))
    coffees_qs = list(Coffee.objects.filter(partner__is_approved=True).select_related('partner__user').order_by('-rating_avg'))
    agencies_qs = list(Agency.objects.filter(partner__is_approved=True).select_related('partner__user').order_by('-rating_avg'))

    def safe_get(lst, idx):
        return lst[idx] if idx is not None and idx < len(lst) else None

    return render(request, 'core/bundle_detail.html', {
        'bundle': cfg,
        'hotel': hotel,
        'restaurant': safe_get(rests_qs, cfg['rest_idx']),
        'coffee': safe_get(coffees_qs, cfg['coffee_idx']),
        'agency': safe_get(agencies_qs, cfg['agency_idx']),
    })


def about(request):
    return render(request, 'core/about.html')


def search(request):
    q = request.GET.get('q', '')
    posts = Post.objects.filter(title__icontains=q) if q else Post.objects.none()
    cities = City.objects.filter(name__icontains=q) if q else City.objects.none()
    partners = Partner.objects.filter(is_approved=True, user__username__icontains=q) if q else Partner.objects.none()
    return render(request, 'core/search.html', {
        'q': q, 'posts': posts, 'cities': cities, 'partners': partners
    })
