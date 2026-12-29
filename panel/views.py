import calendar
from collections import defaultdict
from datetime import date, timedelta
from functools import wraps
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from tours.emails import build_email_context, send_booking_emails
from tours.models import BookingInquiry, Destination, SiteSettings, Tour
from tours.translator import auto_translate_destination, auto_translate_tour
from .forms import PanelBookingForm, PanelDestinationForm, PanelSiteSettingsForm, PanelTourForm


def staff_required(view_func):
    @login_required(login_url='panel:login')
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_staff:
            messages.error(request, 'No tienes permisos para acceder al panel.')
            return redirect('panel:login')
        return view_func(request, *args, **kwargs)
    return _wrapped


def panel_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('panel:dashboard')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            next_url = request.GET.get('next') or 'panel:dashboard'
            return redirect(next_url)
        messages.error(request, 'Usuario o contraseña incorrectos.')

    return render(request, 'panel/login.html')


def panel_logout(request):
    logout(request)
    return redirect('panel:login')


@staff_required
def dashboard(request):
    status_filter = request.GET.get('estado', '').strip()
    tour_filter = request.GET.get('tour', '').strip()
    date_filter = request.GET.get('fecha', '').strip()
    view_mode = request.GET.get('vista', 'lista').strip()
    if view_mode not in ('lista', 'mensual', 'semanal', 'diario'):
        view_mode = 'lista'

    today = timezone.localdate()
    try:
        ref_date = date.fromisoformat(date_filter) if date_filter else today
    except ValueError:
        ref_date = today

    month_param = request.GET.get('mes', '').strip()
    try:
        if month_param:
            y, m = map(int, month_param.split('-'))
            month_start = date(y, m, 1)
        else:
            month_start = ref_date.replace(day=1)
    except (ValueError, TypeError):
        month_start = today.replace(day=1)

    bookings = BookingInquiry.objects.select_related('tour').order_by(
        F('travel_date').asc(nulls_last=True), '-created_at'
    )
    if status_filter:
        bookings = bookings.filter(status=status_filter)
    if tour_filter:
        bookings = bookings.filter(tour_id=tour_filter)
    if view_mode == 'lista' and date_filter:
        bookings = bookings.filter(travel_date=ref_date)

    bookings_by_date = defaultdict(list)
    unscheduled_bookings = []
    for b in bookings:
        if b.travel_date:
            bookings_by_date[b.travel_date].append(b)
        else:
            unscheduled_bookings.append(b)

    month_weeks = []
    prev_month = next_month = ''
    week_days = []
    prev_week = next_week = ''
    day_bookings = []
    prev_day = next_day = ''

    if view_mode == 'mensual':
        cal = calendar.Calendar(firstweekday=0)
        for week in cal.monthdatescalendar(month_start.year, month_start.month):
            month_weeks.append([
                {
                    'date': d,
                    'in_month': d.month == month_start.month,
                    'is_today': d == today,
                    'bookings': bookings_by_date.get(d, []),
                }
                for d in week
            ])
        prev_m = (month_start - timedelta(days=1)).replace(day=1)
        next_m = (month_start + timedelta(days=32)).replace(day=1)
        prev_month = prev_m.strftime('%Y-%m')
        next_month = next_m.strftime('%Y-%m')

    elif view_mode == 'semanal':
        week_start = ref_date - timedelta(days=ref_date.weekday())
        week_days = [
            {
                'date': week_start + timedelta(days=i),
                'is_today': (week_start + timedelta(days=i)) == today,
                'bookings': bookings_by_date.get(week_start + timedelta(days=i), []),
            }
            for i in range(7)
        ]
        prev_week = (week_start - timedelta(days=7)).isoformat()
        next_week = (week_start + timedelta(days=7)).isoformat()

    elif view_mode == 'diario':
        day_bookings = bookings_by_date.get(ref_date, [])
        prev_day = (ref_date - timedelta(days=1)).isoformat()
        next_day = (ref_date + timedelta(days=1)).isoformat()

    stats = {
        'pending': BookingInquiry.objects.filter(status='pending').count(),
        'contacted': BookingInquiry.objects.filter(status='contacted').count(),
        'confirmed': BookingInquiry.objects.filter(status='confirmed').count(),
        'active_tours': Tour.objects.filter(is_active=True).count(),
    }

    return render(
        request,
        'panel/dashboard.html',
        {
            'bookings': bookings,
            'stats': stats,
            'tours': Tour.objects.all(),
            'status_choices': BookingInquiry.STATUS_CHOICES,
            'status_filter': status_filter,
            'tour_filter': tour_filter,
            'date_filter': date_filter,
            'view_mode': view_mode,
            'ref_date': ref_date,
            'today': today,
            'month_start': month_start,
            'month_weeks': month_weeks,
            'prev_month': prev_month,
            'next_month': next_month,
            'week_days': week_days,
            'prev_week': prev_week,
            'next_week': next_week,
            'day_bookings': day_bookings,
            'prev_day': prev_day,
            'next_day': next_day,
            'unscheduled_bookings': unscheduled_bookings,
        },
    )


@staff_required
def booking_status_update(request, pk):
    booking = get_object_or_404(BookingInquiry, pk=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        valid = dict(BookingInquiry.STATUS_CHOICES)
        if new_status in valid:
            booking.status = new_status
            booking.save(update_fields=['status'])
            messages.success(request, f'Estado de {booking.full_name} actualizado a "{valid[new_status]}".')
    return redirect(request.POST.get('next') or 'panel:dashboard')


@staff_required
def booking_confirm_payment(request, pk):
    booking = get_object_or_404(BookingInquiry, pk=pk)
    if request.method == 'POST':
        booking.payment_status = 'paid'
        booking.status = 'confirmed'
        if booking.payment_method == 'pending':
            booking.payment_method = 'transfer'
        if not booking.payment_ref:
            code = booking.booking_code or f'TSS-{booking.pk:04d}'
            booking.payment_ref = f'TRANSF-{code}'
        booking.paid_at = timezone.now()
        booking.save(update_fields=['payment_status', 'status', 'payment_method', 'payment_ref', 'paid_at'])
        send_booking_emails(booking, request=request, lang='es')
        messages.success(
            request,
            f'Pago confirmado para {booking.full_name} ({booking.booking_code}). Reserva confirmada y tarjeta de embarque enviada.',
        )
    return redirect(request.POST.get('next') or 'panel:dashboard')


@staff_required
def booking_create(request):
    if request.method == 'POST':
        form = PanelBookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Reserva agregada a la agenda.')
            return redirect('panel:dashboard')
    else:
        form = PanelBookingForm()
    return render(request, 'panel/booking_form.html', {'form': form, 'title': 'Nueva Reserva en Agenda'})


@staff_required
def tour_list_panel(request):
    tours = Tour.objects.select_related('destination').all()
    return render(request, 'panel/tours_list.html', {'tours': tours})


@staff_required
def tour_create_panel(request):
    if request.method == 'POST':
        form = PanelTourForm(request.POST, request.FILES)
        if form.is_valid():
            tour = form.save()
            translated = auto_translate_tour(tour)
            msg = 'Tour creado correctamente.'
            if translated:
                msg += ' Traducción al inglés generada automáticamente con Gemini.'
            messages.success(request, msg)
            return redirect('panel:tours')
    else:
        form = PanelTourForm()
    return render(request, 'panel/tour_form.html', {'form': form, 'title': 'Nuevo Tour'})


@staff_required
def tour_edit_panel(request, pk):
    tour = get_object_or_404(Tour, pk=pk)
    if request.method == 'POST':
        form = PanelTourForm(request.POST, request.FILES, instance=tour)
        if form.is_valid():
            tour = form.save()
            translated = auto_translate_tour(tour)
            msg = f'Tour "{tour.title}" actualizado.'
            if translated:
                msg += ' Campos vacíos en inglés traducidos con Gemini.'
            messages.success(request, msg)
            return redirect('panel:tours')
    else:
        form = PanelTourForm(instance=tour)
    return render(request, 'panel/tour_form.html', {'form': form, 'title': f'Editar: {tour.title}', 'tour': tour})


@staff_required
def tour_toggle_panel(request, pk):
    tour = get_object_or_404(Tour, pk=pk)
    if request.method == 'POST':
        tour.is_active = not tour.is_active
        tour.save(update_fields=['is_active'])
        estado = 'activado' if tour.is_active else 'pausado'
        messages.success(request, f'Tour "{tour.title}" {estado}.')
    return redirect('panel:tours')


@staff_required
def destinations_panel(request):
    if request.method == 'POST':
        form = PanelDestinationForm(request.POST)
        if form.is_valid():
            dest = form.save()
            translated = auto_translate_destination(dest)
            msg = 'Destino guardado.'
            if translated:
                msg += ' Traducción al inglés generada automáticamente con Gemini.'
            messages.success(request, msg)
            return redirect('panel:destinations')
    else:
        form = PanelDestinationForm()
    destinations = Destination.objects.all()
    return render(request, 'panel/destinations.html', {'destinations': destinations, 'form': form})


@staff_required
def destination_toggle_panel(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    if request.method == 'POST':
        destination.is_active = not destination.is_active
        destination.save(update_fields=['is_active'])
        estado = 'activado' if destination.is_active else 'ocultado'
        messages.success(request, f'Destino "{destination.name}" {estado}.')
    return redirect('panel:destinations')


@staff_required
def settings_panel(request):
    settings_obj, _ = SiteSettings.objects.get_or_create(pk=1)
    if request.method == 'POST':
        form = PanelSiteSettingsForm(request.POST, instance=settings_obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Configuración del sitio guardada.')
            return redirect('panel:settings')
    else:
        form = PanelSiteSettingsForm(instance=settings_obj)
    return render(request, 'panel/settings.html', {'form': form})


@staff_required
def email_preview_customer(request, booking_code):
    booking = get_object_or_404(BookingInquiry.objects.select_related('tour'), booking_code=booking_code)
    lang = 'en' if request.GET.get('lang') == 'en' else 'es'
    ctx = build_email_context(booking, request=request, lang=lang)
    return render(request, 'emails/boarding_pass.html', ctx)


@staff_required
def email_preview_agency(request, booking_code):
    booking = get_object_or_404(BookingInquiry.objects.select_related('tour'), booking_code=booking_code)
    ctx = build_email_context(booking, request=request, lang='es')
    return render(request, 'emails/agency_notification.html', ctx)
