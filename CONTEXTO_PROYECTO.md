# Contexto del Proyecto — Turismo San Sebastián

Documento de traspaso para continuar el desarrollo sin perder contexto.

## 1. Objetivo y Contexto Comercial
- **Cliente:** Turismo San Sebastián (agencia de turismo receptivo en Terminal de Buses de Puerto Montt, Av. Diego Portales 1001, Local 7, Puerto Montt, Chile).
- **Sitio actual del cliente:** `https://www.turismosansebastian.cl/web/`
- **Diagnóstico del sitio actual (WordPress):**
  - Montado en subcarpeta `/web/` usando tema **Traveler** (`traveler` / `traveler-child`), **WPBakery (`js_composer`)**, **WooCommerce** y **Join.chat (`creame-whatsapp-me`)**.
  - Tiene páginas demo en inglés sin limpiar (`become-local-expert`, `top-search-layout`, etc.), no tiene `meta description` en el home y el `<title>` es repetitivo.
- **Propuesta:** Reemplazar WordPress por una aplicación **Django** estable (sin plugins que se rompan), con **panel autoadministrable corporativo**, **gestión de agendas/reservas** y **SEO local optimizado para turismo en Puerto Montt**.

---

## 2. Ubicación de Carpetas
- **Proyecto Django principal:** `/home/soporte/Proyectos/Web-y-Apps/turismosansebastian`
- **Demo estática para GitHub Pages:** `/home/soporte/Proyectos/Web-y-Apps/turismosansebastian-demo-estatica` (HTML/CSS/JS puro con rutas relativas y `localStorage`, lista para subir a GitHub Pages).
- *(Nota: existe una carpeta vacía `/home/soporte/proyectos/websyapps` creada inicialmente por error que no contiene archivos).*

---

## 3. Arquitectura del Proyecto Django
- **Stack:** Python 3.12, Django 6.1, SQLite (`db.sqlite3`), Pillow.
- **Apps:**
  - `config/`: `settings.py` (`es-cl`, `America/Santiago`), `urls.py` (incluye `sitemap.xml` y redirecciones `301` desde `/web/` y `/web/buscador/`).
  - `tours/`: sitio público, SEO y catálogo.
    - Modelos en `tours/models.py`: `SiteSettings`, `Destination`, `Tour`, `BookingInquiry`.
    - Datos iniciales en `tours/management/commands/seed_tours.py` (6 destinos y 8 tours reales extraídos de la web actual con sus precios e imágenes).
    - SEO: `meta description`, Open Graph, `canonical`, JSON-LD (`TravelAgency` y `TouristTrip`), `sitemap.xml` y `robots.txt`.
  - `panel/`: panel autoadministrable corporativo en `/panel/` (separado de `/admin/`).
    - Login corporativo a pantalla dividida en `/panel/login/`.
    - **Agenda y Reservas (`/panel/`):** alternable entre vistas **Lista**, **Mensual**, **Semanal** y **Diario** (`?vista=lista|mensual|semanal|diario`), con filtros por estado, tour y fecha, cambio de estado en 1 clic, creación manual de reservas y botón directo a WhatsApp.
    - **Gestión de Tours, Destinos y Configuración:** CRUD completo desde `/panel/tours/`, `/panel/destinos/` y `/panel/configuracion/`.

---

## 4. Decisiones de Diseño Ya Aplicadas
- **Hero del sitio público:** usa la imagen del volcán (`volcan-scaled.jpeg`), centrada (`background-position: center 45%`), y `lago.jpg` quedó en el banner de experiencia.
- **Video:** se eliminó la sección del video de YouTube ("¿Cómo hacer la reserva?") de la portada y su enlace del footer.
- **Panel corporativo:** estética *slate/navy* (`#0f172a` + `#1d4ed8`), tipografía `Inter` y **sin emojis** en toda la interfaz del panel.

---

## 5. Comandos Útiles y Credenciales Demo
- **Ejecutar pruebas (8 tests):**
  ```bash
  cd /home/soporte/Proyectos/Web-y-Apps/turismosansebastian
  python3 manage.py test
  ```
- **Levantar servidor local:**
  ```bash
  cd /home/soporte/Proyectos/Web-y-Apps/turismosansebastian
  python3 manage.py runserver 127.0.0.1:8000
  ```
- **URLs clave:**
  - Sitio público: `http://127.0.0.1:8000/`
  - Panel corporativo: `http://127.0.0.1:8000/panel/login/`
  - Admin Django: `http://127.0.0.1:8000/admin/`
- **Credenciales demo:** usuario `admin` / contraseña `demo1234`

---

## 6. Próximos Pasos Pendientes
1. **Integración de pagos con Flow.cl:**
   - Crear app/módulo de pagos con firma **HMAC-SHA256** (`apiKey` + `secretKey` vía variables de entorno).
   - Modelo `PaymentTransaction` vinculado a `BookingInquiry`.
   - Endpoints `create`, `urlConfirmation` (webhook POST que consulta `/api/payment/getStatus` y confirma automáticamente la reserva en la Agenda) y `urlReturn`.
   - Botón en `/panel/` para generar links de pago Flow y enviarlos por WhatsApp.
2. **Despliegue a producción:** configurar Gunicorn + Nginx + PostgreSQL + HTTPS (necesario para el webhook de Flow) y definir redirecciones `301` completas si había URLs antiguas indexadas bajo `/web/`.
