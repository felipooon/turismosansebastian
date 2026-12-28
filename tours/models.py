from django.db import models
from django.urls import reverse
from django.utils.text import slugify


def generate_unique_slug(instance, value, slug_field='slug'):
    base_slug = slugify(value) or 'item'
    slug = base_slug
    model_cls = instance.__class__
    counter = 2
    while model_cls.objects.filter(**{slug_field: slug}).exclude(pk=instance.pk).exists():
        slug = f'{base_slug}-{counter}'
        counter += 1
    return slug


class SiteSettings(models.Model):
    """Configuración global editable desde el panel sin tocar código."""

    site_name = models.CharField(max_length=120, default='Turismo San Sebastián')
    tagline = models.CharField(
        max_length=200,
        default='Viajes y Tours en Puerto Montt y la X Región de Los Lagos',
    )
    meta_description = models.TextField(
        default=(
            'Agencia de turismo en Puerto Montt con más de 20 años de experiencia. '
            'Tours a Chiloé, Volcán Osorno, Saltos del Petrohué, Carretera Austral y Termas de Puyehue.'
        )
    )
    phone = models.CharField(max_length=40, default='+56 65 2266124')
    whatsapp_number = models.CharField(
        max_length=20,
        default='56900000000',
        help_text='Número internacional sin +, ej: 56912345678',
    )
    email = models.EmailField(default='turismosansebastian12@gmail.com')
    address = models.CharField(
        max_length=200,
        default='Terminal de Buses de Puerto Montt, Av. Diego Portales 1001, Local 7',
    )
    years_experience = models.PositiveIntegerField(default=20)
    youtube_video_id = models.CharField(max_length=32, default='V6GLldoZByI')
    logo_url = models.URLField(
        default='https://www.turismosansebastian.cl/web/wp-content/uploads/2018/12/logoturismo.png'
    )
    hero_image_url = models.URLField(
        default='https://www.turismosansebastian.cl/web/wp-content/uploads/2020/10/volcan-scaled.jpeg'
    )
    about_image_url = models.URLField(
        default='https://www.turismosansebastian.cl/web/wp-content/uploads/2020/10/IMG_1374-800x600.jpg'
    )
    about_bg_url = models.URLField(
        default='https://www.turismosansebastian.cl/web/wp-content/uploads/2020/10/lago.jpg'
    )

    class Meta:
        verbose_name = 'Configuración del Sitio'
        verbose_name_plural = 'Configuración del Sitio'

    def __str__(self):
        return self.site_name


class Destination(models.Model):
    """Destinos principales de la Región de Los Lagos."""

    name = models.CharField('Nombre', max_length=120)
    slug = models.SlugField(unique=True, blank=True)
    summary = models.TextField('Resumen', blank=True)
    seo_title = models.CharField('Título SEO', max_length=160, blank=True)
    seo_description = models.CharField('Descripción SEO', max_length=300, blank=True)
    image_url = models.URLField('URL de imagen', blank=True)
    order = models.PositiveIntegerField('Orden', default=0)
    is_active = models.BooleanField('Activo', default=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Destino'
        verbose_name_plural = 'Destinos'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generate_unique_slug(self, self.name)
        super().save(*args, **kwargs)


class Tour(models.Model):
    """Excursiones y paquetes turísticos autoadministrables."""

    title = models.CharField('Título del tour', max_length=160)
    slug = models.SlugField(unique=True, blank=True)
    destination = models.ForeignKey(
        Destination,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='tours',
        verbose_name='Destino',
    )
    price_from = models.PositiveIntegerField('Precio desde (CLP)', default=30000)
    duration = models.CharField('Duración', max_length=80, default='Full Day')
    departure_point = models.CharField(
        'Punto de salida',
        max_length=160,
        default='Terminal de Buses de Puerto Montt',
    )
    short_description = models.CharField('Descripción corta', max_length=260)
    description = models.TextField('Descripción completa')
    includes = models.TextField(
        'Qué incluye (una línea por ítem)',
        blank=True,
        default='Transporte turístico autorizado\nGuía local en español\nSeguro de pasajeros',
    )
    not_includes = models.TextField(
        'No incluye (una línea por ítem)',
        blank=True,
        default='Almuerzo\nEntradas a parques o museos',
    )
    itinerary = models.TextField('Itinerario referencial', blank=True)
    image = models.ImageField('Imagen principal (archivo)', upload_to='tours/', blank=True, null=True)
    image_url = models.URLField('URL de imagen externa', blank=True)
    seo_title = models.CharField('Título SEO', max_length=160, blank=True)
    seo_description = models.CharField('Descripción SEO', max_length=300, blank=True)
    is_featured = models.BooleanField('Destacado en portada', default=True)
    is_active = models.BooleanField('Activo', default=True)
    order = models.PositiveIntegerField('Orden', default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'title']
        verbose_name = 'Tour'
        verbose_name_plural = 'Tours'

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generate_unique_slug(self, self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('tours:tour_detail', kwargs={'slug': self.slug})

    def get_image_url(self):
        if self.image:
            return self.image.url
        return self.image_url

    def formatted_price(self):
        return f"${self.price_from:,}".replace(',', '.')

    def includes_list(self):
        return [line.strip() for line in self.includes.splitlines() if line.strip()]

    def not_includes_list(self):
        return [line.strip() for line in self.not_includes.splitlines() if line.strip()]


class BookingInquiry(models.Model):
    """Solicitudes de reserva o cotización recibidas desde la web."""

    STATUS_CHOICES = [
        ('pending', 'Pendiente'),
        ('contacted', 'Contactado'),
        ('confirmed', 'Confirmada'),
        ('cancelled', 'Cancelada'),
    ]

    tour = models.ForeignKey(
        Tour,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='inquiries',
        verbose_name='Tour',
    )
    full_name = models.CharField('Nombre completo', max_length=120)
    email = models.EmailField('Correo electrónico')
    phone = models.CharField('Teléfono / WhatsApp', max_length=40)
    travel_date = models.DateField('Fecha tentativa', null=True, blank=True)
    adults = models.PositiveIntegerField('Adultos', default=1)
    children = models.PositiveIntegerField('Niños', default=0)
    notes = models.TextField('Comentarios', blank=True)
    status = models.CharField('Estado', max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField('Fecha de solicitud', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Solicitud de Reserva'
        verbose_name_plural = 'Solicitudes de Reserva'

    def __str__(self):
        tour_name = self.tour.title if self.tour else 'Consulta general'
        return f'{self.full_name} - {tour_name}'
