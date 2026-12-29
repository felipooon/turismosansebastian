# Pendientes — Turismo San Sebastián

Lista de tareas pendientes para llevar el proyecto Django a producción.

---

## 1. Imprescindible para salir a producción
- [ ] **Pagos reales con Flow.cl:** reemplazar el botón *Demo* del checkout (`/checkout/<código>/`) por la integración real con firma HMAC-SHA256 (`apiKey` y `secretKey` en variables de entorno), endpoint webhook `urlConfirmation` (validando estado en `/api/payment/getStatus`) y `urlReturn`.
- [ ] **Correos reales (SMTP):** reemplazar `console.EmailBackend` en `config/settings.py` por SMTP real (Gmail App Password, Brevo, Resend u otro) para enviar las tarjetas de embarque y los avisos a la agencia.
- [ ] **Configuración de producción y seguridad:**
  - `DEBUG = False`
  - `SECRET_KEY` en variable de entorno
  - `ALLOWED_HOSTS` con el dominio real
  - Gunicorn + Nginx + **HTTPS** (obligatorio para el webhook de Flow)
  - Evaluar PostgreSQL en lugar de SQLite
- [ ] **Alta en buscadores e IA:**
  - Enviar `sitemap.xml` en **Google Search Console** y **Bing Webmaster Tools** (ChatGPT Search y Copilot se apoyan en Bing)
  - Verificar **Google Business Profile** con dirección exacta, horario, teléfono y reseñas reales
  - Registrar/enlazar perfil de **TripAdvisor** o **Sernatur** en `sameAs` del JSON-LD `TravelAgency` cuando estén confirmados

---

## 2. Datos reales por confirmar con la agencia
- [ ] **Número de WhatsApp real** en `/panel/configuracion/` (actualmente figura el placeholder `56900000000`).
- [ ] **Número de oficina/local exacto** en el Terminal de Buses de Puerto Montt (actualmente figura `Local 7`).
- [ ] **Tarifas de niño (`child_price`)** reales para cada tour en `/panel/tours/`.
- [ ] **Datos bancarios** para mostrarlos en la confirmación de reserva y en el correo cuando el cliente elige *Transferencia bancaria*.
- [ ] **Migrar imágenes locales:** actualmente `logo`, `hero` y varias fotos apuntan a URLs del WordPress antiguo (`turismosansebastian.cl/web/wp-content/...`). Descargarlas/subirlas antes de apagar WordPress para que no se rompan.
- [ ] **Redirecciones `301` completas:** revisar en Google Search Console qué URLs antiguas bajo `/web/...` están indexadas y agregar las redirecciones correspondientes en `config/urls.py`.

---

## 3. Mejoras opcionales (Fase 2)
- [x] **Traducción automática al guardar tours/destinos nuevos:** campos `*_en` opcionales en BD + integración con Gemini API al guardar desde `/panel/` (con fallback seguro a español si no hay `GEMINI_API_KEY` o falla la red).
- [ ] **Control de cupos / disponibilidad por fecha** (máximo de pasajeros por salida).
- [ ] **Edición completa de destinos** desde `/panel/destinos/` (actualmente se pueden crear y ocultar/activar).
- [ ] **Exportar agenda a Excel/CSV** desde `/panel/`.
- [ ] **Página de Términos y Condiciones / Política de Cancelación** (recomendado para pagos con Flow).
- [ ] **Cambiar contraseña demo (`admin` / `demo1234`)** antes de publicar en producción.

---

## Estado actual completado (referencia rápida)
- Sitio público y panel corporativo `/panel/` siempre en español, barra lateral fija a `100vh`.
- SEO técnico y para agentes de IA (`/robots.txt`, `/llms.txt`, `/llms-full.txt`, `/api/tours.json`, `/sitemap.xml`, JSON-LD `TravelAgency`/`WebSite`/`TouristTrip`/`BreadcrumbList`/`FAQPage`/`ItemList`, URLs limpias `/destinos/<slug>/`).
- SEO (`seo_title` / `seo_description`) y slugs autogenerados al guardar.
- Selector de idioma Español / Inglés con banderas SVG (`ES` / `EN`).
- Instagram oficial (`@turismosansebastianpm12`) integrado en footer, JSON-LD y endpoints de IA.
- Checkout con cálculo de tarifas adulto/niño, código `TSS-XXXX`, confirmación demo/transferencia y botón **Confirmar pago** en el panel.
- Correos HTML + texto plano: **Tarjeta de Embarque** al cliente (ES/EN) y **Aviso de agendamiento** interno a la agencia, con vista previa desde `/panel/`.
- Suite de pruebas: **14/14 tests OK** (`python3 manage.py test`).
