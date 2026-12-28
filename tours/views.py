from django.contrib import messages
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from .forms import BookingInquiryForm
from .models import Destination, Tour


def home(request):
    featured_tours = Tour.objects.filter(is_active=True, is_featured=True)[:8]
    destinations = Destination.objects.filter(is_active=True)
    return render(
        request,
        'tours/home.html',
        {
            'featured_tours': featured_tours,
            'destinations': destinations,
        },
    )


def tour_list(request):
    tours = Tour.objects.filter(is_active=True).select_related('destination')
    destinations = Destination.objects.filter(is_active=True)

    dest_slug = request.GET.get('destino', '').strip()
    query = request.GET.get('q', '').strip()
    travel_date = request.GET.get('fecha', '').strip()
    adults = request.GET.get('adultos', '1')
    children = request.GET.get('ninos', '0')

    selected_destination = None
    if dest_slug:
        selected_destination = Destination.objects.filter(slug=dest_slug, is_active=True).first()
        if selected_destination:
            tours = tours.filter(destination=selected_destination)

    if query:
        tours = tours.filter(
            Q(title__icontains=query)
            | Q(short_description__icontains=query)
            | Q(description__icontains=query)
            | Q(destination__name__icontains=query)
        )

    return render(
        request,
        'tours/tour_list.html',
        {
            'tours': tours,
            'destinations': destinations,
            'selected_destination': selected_destination,
            'dest_slug': dest_slug,
            'query': query,
            'travel_date': travel_date,
            'adults': adults,
            'children': children,
        },
    )


def tour_detail(request, slug):
    tour = get_object_or_404(Tour.objects.select_related('destination'), slug=slug, is_active=True)
    related_tours = Tour.objects.filter(is_active=True).exclude(pk=tour.pk)[:3]

    initial = {
        'adults': request.GET.get('adultos', 1),
        'children': request.GET.get('ninos', 0),
        'travel_date': request.GET.get('fecha') or None,
    }

    if request.method == 'POST':
        form = BookingInquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            inquiry.tour = tour
            inquiry.save()
            messages.success(
                request,
                f'¡Solicitud recibida para "{tour.title}"! Te contactaremos a la brevedad para confirmar disponibilidad.',
            )
            return redirect('tours:tour_detail', slug=tour.slug)
    else:
        form = BookingInquiryForm(initial=initial)

    return render(
        request,
        'tours/tour_detail.html',
        {
            'tour': tour,
            'related_tours': related_tours,
            'form': form,
        },
    )


def robots_txt(request):
    lines = [
        'User-agent: *',
        'Allow: /',
        'Disallow: /admin/',
        f"Sitemap: {request.build_absolute_uri('/sitemap.xml')}",
    ]
    return HttpResponse('\n'.join(lines), content_type='text/plain')
