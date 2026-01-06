# ============================================================================
# DJANGO SETTINGS FILE
# ============================================================================
# File ini berisi semua konfigurasi untuk aplikasi Django
# Settings ini mengatur: database, static files, middleware, apps, dll

from pathlib import Path
import os
# load_dotenv: Untuk load environment variables dari file .env
from dotenv import load_dotenv

# BASE_DIR: Path ke root directory project (folder portfolio-main)
# Path(__file__): Path ke file settings.py ini
# .resolve().parent.parent: Naik 2 level (settings.py -> portfolio -> portfolio-main)
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables dari file .env di root directory
# Environment variables digunakan untuk menyimpan sensitive data (SECRET_KEY, dll)
load_dotenv(os.path.join(BASE_DIR, '.env'))

# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# ============================================================================
# SECURITY SETTINGS
# ============================================================================

# SECRET_KEY: Kunci rahasia untuk enkripsi (session, CSRF token, dll)
# JANGAN pernah commit SECRET_KEY ke git!
# Ambil dari environment variable, jika tidak ada gunakan default (development only)
SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')

# DEBUG: Mode debug (True = development, False = production)
# Jika True: Menampilkan error detail, auto-reload saat code berubah
# Jika False: Menyembunyikan error detail, lebih aman untuk production
# Ambil dari environment variable, default True untuk development
DEBUG = os.getenv('DEBUG', 'True').lower() in ['1', 'true', 'yes']

# ALLOWED_HOSTS: List domain yang diizinkan mengakses website
# Di production, isi dengan domain website (contoh: ['example.com', 'www.example.com'])
# Di development, gunakan '127.0.0.1' dan 'localhost'
ALLOWED_HOSTS = [
    "localhost",
    "127.0.0.1",
    ".onrender.com",
]


# CSRF_TRUSTED_ORIGINS: List origin yang diizinkan untuk CSRF
# Di production, isi dengan domain website (contoh: ['https://example.com'])
CSRF_TRUSTED_ORIGINS = os.getenv('CSRF_TRUSTED_ORIGINS', 'http://127.0.0.1:8000').split(',')

# ============================================================================
# APPLICATION DEFINITION
# ============================================================================

# INSTALLED_APPS: List aplikasi Django yang diinstall
# Urutan penting! Beberapa app bergantung pada app lain
INSTALLED_APPS = [
    # Unfold: Custom admin theme (harus sebelum django.contrib.admin)
    'unfold',
    
    # Django Built-in Apps
    'django.contrib.admin',        # Admin interface
    'django.contrib.auth',         # Authentication system (login, logout, user)
    'django.contrib.contenttypes', # Content types framework
    'django.contrib.sessions',     # Session framework
    'django.contrib.messages',     # Messaging framework (untuk flash messages)
    'django.contrib.staticfiles',  # Static files management (CSS, JS, images)

    # Custom Apps
    'core.apps.CoreConfig',        # Aplikasi core (portfolio models, views, urls)
]

# ============================================================================
# MIDDLEWARE
# ============================================================================
# Middleware: Komponen yang diproses sebelum request sampai ke view
# Urutan sangat penting! Diproses dari atas ke bawah (request) dan bawah ke atas (response)

MIDDLEWARE = [
    # SecurityMiddleware: Menambahkan security headers (HTTPS redirect, dll)
    'django.middleware.security.SecurityMiddleware',
    
    # WhiteNoiseMiddleware: Men-serve static files (CSS/JS admin & assets) meskipun DEBUG=False.
    # Sumber: paket whitenoise, dipanggil sebelum middleware lain agar static sudah siap.
    # Tanpa ini, saat DEBUG=False halaman admin kehilangan CSS karena static tidak di-serve oleh runserver.
    'whitenoise.middleware.WhiteNoiseMiddleware',
    
    # SessionMiddleware: Mengelola session (login state, dll)
    'django.contrib.sessions.middleware.SessionMiddleware',
    
    # CommonMiddleware: Common utilities (URL rewriting, dll)
    'django.middleware.common.CommonMiddleware',
    
    # CsrfViewMiddleware: CSRF protection (Cross-Site Request Forgery)
    'django.middleware.csrf.CsrfViewMiddleware',
    
    # AuthenticationMiddleware: Menambahkan request.user ke setiap request
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    
    # MessageMiddleware: Mengelola flash messages
    'django.contrib.messages.middleware.MessageMiddleware',
    
    # XFrameOptionsMiddleware: Mencegah clickjacking (X-Frame-Options header)
    'django.middleware.clickjacking.XFrameOptionsMiddleware',

    # CustomErrorPageMiddleware: Menangani status 503/504 dan merender template khusus
    # Sumber: core.middleware.CustomErrorPageMiddleware (dibuat di core/middleware.py)
    # Tujuan: memastikan user melihat halaman ramah ketika service unavailable/gateway timeout
    'core.middleware.CustomErrorPageMiddleware',
]

# ============================================================================
# URL CONFIGURATION
# ============================================================================

# ROOT_URLCONF: File URL utama (root URL configuration)
# Django akan membaca file ini untuk routing URL
ROOT_URLCONF = 'portfolio.urls'

# ============================================================================
# TEMPLATE CONFIGURATION
# ============================================================================

TEMPLATES = [
    {
        # BACKEND: Engine template yang digunakan (Django template language)
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        
        # DIRS: List folder yang berisi template (di luar app)
        # Template di folder 'templates' di root directory
        'DIRS': [os.path.join(BASE_DIR / 'templates')],
        
        # APP_DIRS: True = Django akan mencari template di folder 'templates' di setiap app
        'APP_DIRS': True,
        
        # OPTIONS: Konfigurasi tambahan untuk template
        'OPTIONS': {
            # context_processors: Function yang menambahkan variable ke semua template
            'context_processors': [
                # request: Menambahkan request object ke template
                'django.template.context_processors.request',
                
                # auth: Menambahkan user object ke template (request.user)
                'django.contrib.auth.context_processors.auth',
                
                # messages: Menambahkan messages (flash messages) ke template
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# WSGI_APPLICATION: WSGI application untuk deployment
WSGI_APPLICATION = 'portfolio.wsgi.application'


# ============================================================================
# DATABASE CONFIGURATION
# ============================================================================
# Database: Tempat menyimpan data (models)

DATABASES = {
    'default': {
        # ENGINE: Database engine yang digunakan
        # sqlite3: Database file-based (cocok untuk development)
        # Untuk production, gunakan PostgreSQL atau MySQL
        'ENGINE': 'django.db.backends.sqlite3',
        
        # NAME: Path ke file database SQLite
        # File akan dibuat di root directory dengan nama db.sqlite3
        'NAME': os.path.join(BASE_DIR / 'db.sqlite3'),
    }
}


# ============================================================================
# PASSWORD VALIDATION
# ============================================================================
# Validator untuk password saat user membuat akun atau mengubah password
# Django akan memvalidasi password sesuai dengan validator ini

AUTH_PASSWORD_VALIDATORS = [
    # UserAttributeSimilarityValidator: Password tidak boleh terlalu mirip dengan username/email
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    
    # MinimumLengthValidator: Password minimal 8 karakter (default)
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    
    # CommonPasswordValidator: Password tidak boleh password umum (contoh: "password123")
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    
    # NumericPasswordValidator: Password tidak boleh hanya angka
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# ============================================================================
# INTERNATIONALIZATION (i18n)
# ============================================================================
# Konfigurasi untuk bahasa dan timezone

# LANGUAGE_CODE: Bahasa default untuk aplikasi
LANGUAGE_CODE = 'en-us'

# TIME_ZONE: Timezone default untuk aplikasi
# UTC: Coordinated Universal Time (standar internasional)
# Untuk Indonesia, bisa gunakan 'Asia/Jakarta'
TIME_ZONE = 'UTC'

# USE_I18N: Aktifkan internationalization (multi-bahasa)
USE_I18N = True

# USE_TZ: Gunakan timezone-aware datetime (disarankan True)
USE_TZ = True


# ============================================================================
# STATIC FILES CONFIGURATION
# ============================================================================
# Static files: File yang tidak berubah (CSS, JavaScript, images)

# STATIC_URL: URL prefix untuk static files
# Contoh: /static/style.css akan di-serve dari STATIC_ROOT atau STATICFILES_DIRS
STATIC_URL = '/static/'

# STATIC_ROOT: Folder untuk collect static files saat production (python manage.py collectstatic)
# Semua static files dari semua app akan dikumpulkan di sini
# Gunakan Path object langsung agar path jelas dan konsisten di semua OS
STATIC_ROOT = BASE_DIR / 'static'

# STATICFILES_DIRS: List folder yang berisi static files tambahan (di luar app)
# Django akan mencari static files di folder 'statics' di root directory
STATICFILES_DIRS = [BASE_DIR / "statics"]

# STATICFILES_STORAGE: Backend yang digunakan untuk melayani static files.
# Menggunakan WhiteNoise compressed+manifest supaya file dikompresi dan referensi cache-busted.
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# ============================================================================
# MEDIA FILES CONFIGURATION
# ============================================================================
# Media files: File yang di-upload user (images, documents, dll)

# MEDIA_URL: URL prefix untuk media files
# HARUS diawali dan diakhiri dengan '/' (contoh benar: '/media/')
# Contoh: /media/avatar.jpg akan di-serve dari MEDIA_ROOT
MEDIA_URL = '/media/'

# MEDIA_ROOT: Folder untuk menyimpan file yang di-upload user
# File dari ImageField, FileField akan disimpan di sini (folder 'media' di root project)
MEDIA_ROOT = BASE_DIR / "media"

# ============================================================================
# DEFAULT PRIMARY KEY FIELD TYPE
# ============================================================================

# DEFAULT_AUTO_FIELD: Tipe field untuk primary key otomatis
# BigAutoField: Integer 64-bit (cocok untuk aplikasi besar)
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ============================================================================
# AUTHENTICATION SETTINGS
# ============================================================================

# LOGIN_URL: URL untuk redirect jika user belum login (untuk @login_required)
# Name dari URL pattern (bukan path)
LOGIN_URL = 'login'

# LOGIN_REDIRECT_URL: URL untuk redirect setelah login berhasil
# Name dari URL pattern (bukan path)
LOGIN_REDIRECT_URL = 'index'

# LOGOUT_REDIRECT_URL: URL untuk redirect setelah logout
# Name dari URL pattern (bukan path)
LOGOUT_REDIRECT_URL = 'login'
