# ============================================================================
# ROOT URL CONFIGURATION
# ============================================================================
# File ini adalah URL configuration utama untuk project Django
# Semua URL akan di-route dari sini

from django.contrib import admin
from django.urls import path, include
# settings: Dipakai untuk mengambil konfigurasi MEDIA_URL dan MEDIA_ROOT
from django.conf import settings
# static: Helper untuk membuat URL pattern yang melayani file media saat development/runserver
from django.conf.urls.static import static


# ============================================================================
# URL PATTERNS
# ============================================================================
urlpatterns = [
    # ========================================================================
    # Admin URL
    # ========================================================================
    # URL: /admin/
    # Fungsi: Django admin interface (untuk manage data di database)
    # admin.site.urls: Include semua URL untuk admin
    path('admin/', admin.site.urls),
    
    # ========================================================================
    # Core App URLs
    # ========================================================================
    # URL: / (root) dan semua URL lainnya
    # Fungsi: Include semua URL dari aplikasi core
    # include('core.urls'): Meng-include URL patterns dari core/urls.py
    # Semua URL di core/urls.py akan di-prefix dengan '' (tidak ada prefix)
    path('', include('core.urls')),
]

# ============================================================================
# MEDIA URLS (agar gambar di folder media/ bisa diakses di browser)
# ============================================================================
# - MEDIA_URL: prefix URL untuk file media (contoh: /media/)
# - MEDIA_ROOT: folder fisik tempat file hasil upload disimpan (folder media/)
# Pola ini membuat URL /media/NAMA_FILE.ext diarahkan ke file di MEDIA_ROOT
# saat DEBUG=True (mode development dengan manage.py runserver).
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# ============================================================================
# CUSTOM ERROR HANDLERS
# ============================================================================
# handler404: dipanggil otomatis ketika URL tidak ditemukan (404)
# Terhubung ke fungsi error_404 di core/views.py yang merender template 404.html
handler404 = 'core.views.error_404'

# handler503: dipanggil ketika service sedang tidak tersedia (503)
# Sumber view: core.views.error_503 yang merender template 503.html
# Middleware core.middleware.CustomErrorPageMiddleware akan memanggil handler ini
# saat response.status_code == 503 agar user melihat halaman ramah.
handler503 = 'core.views.error_503'

# handler504: dipanggil ketika permintaan timeout (Gateway Timeout 504)
# Sumber view: core.views.error_504 yang merender template 504.html
# Middleware core.middleware.CustomErrorPageMiddleware akan memanggil handler ini
# saat response.status_code == 504 sehingga halaman timeout tampil sesuai desain.
handler504 = 'core.views.error_504'
