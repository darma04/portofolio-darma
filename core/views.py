# ============================================================================
# IMPORT STATEMENTS
# ============================================================================
# render: untuk render template HTML
# redirect: untuk redirect ke URL lain
from django.shortcuts import render, redirect
# messages: untuk menampilkan pesan sukses/error ke user
from django.contrib import messages
# get_user_model: untuk mendapatkan model User yang aktif (bisa custom)
from django.contrib.auth import get_user_model
# login_required: decorator untuk memastikan user sudah login
from django.contrib.auth.decorators import login_required
# Import semua model dari aplikasi core
from .models import *

# Mendapatkan model User yang aktif (default: django.contrib.auth.models.User)
User = get_user_model()


# ============================================================================
# VIEW FUNCTIONS
# ============================================================================

def index(request):
    """
    View utama untuk halaman portfolio (homepage)
    
    Fungsi:
    - Menampilkan semua data portfolio (metadata, hero, about, projects, dll)
    - Menangani form "Send Message" dari halaman contact
    - Mengirim data ke template index.html
    
    Args:
        request: HttpRequest object dari Django
    
    Returns:
        HttpResponse: Template index.html dengan context data
    """
    
    # ========================================================================
    # MENGAMBIL DATA DARI DATABASE
    # ========================================================================
    # Ambil metadata aktif (title, description, keywords, logo)
    # .filter(is_active=True): hanya ambil yang aktif
    # .first(): ambil yang pertama (bisa None jika tidak ada)
    metadata = MetaData.objects.filter(is_active=True).first()
    
    # Ambil hero section aktif (greeting, full_name, title, bio)
    hero = Hero.objects.filter(is_active=True).first()
    
    # Ambil about section aktif (about text, avatar)
    about = About.objects.filter(is_active=True).first()
    
    # Ambil process section aktif (description)
    process = Process.objects.filter(is_active=True).first()
    
    # Ambil semua skill groups yang aktif (bisa lebih dari 1)
    skillgroups = SlkillGroup.objects.filter(is_active=True)
    
    # Ambil semua projects yang aktif
    projects = Project.objects.filter(is_active=True)
    
    # Ambil get in touch section aktif (title, description, info items, social links)
    get_in_touch = GetInTouch.objects.filter(is_active=True).first()
    
    # Ambil sections settings (untuk show/hide section di template)
    # .all().first(): ambil semua, lalu ambil yang pertama
    sections = Sections.objects.all().first()
    
    # ========================================================================
    # AMBIL ARTIKEL UNTUK HOMEPAGE
    # ========================================================================
    # Ambil 6 artikel terbaru yang aktif untuk ditampilkan di homepage
    # [:6]: Slice untuk ambil maksimal 6 artikel (terbaru dulu karena ordering = ['-created'])
    articles = Article.objects.filter(is_active=True)[:6]
    
    # ========================================================================
    # MEMBUAT CONTEXT UNTUK TEMPLATE
    # ========================================================================
    # Context adalah dictionary yang berisi data yang akan dikirim ke template
    # Di template bisa diakses dengan {{metadata}}, {{hero}}, dll
    context = {
        'metadata': metadata,      # Data metadata (title, description, dll)
        'hero': hero,              # Data hero section
        'about': about,            # Data about section
        'process': process,        # Data process section
        'skillgroups': skillgroups, # List skill groups
        'projects': projects,      # List projects
        'get_in_touch': get_in_touch, # Data contact section
        'sections': sections,       # Settings untuk show/hide sections
        'articles': articles       # List artikel (6 terbaru untuk homepage)
    }
    
    # ========================================================================
    # MENANGANI FORM SUBMISSION (POST REQUEST)
    # ========================================================================
    # Jika request method adalah POST (form dikirim)
    if request.method == 'POST':
        # Ambil data dari form "Send Message"
        name = request.POST.get('name')        # Nama pengirim
        email = request.POST.get('email')      # Email pengirim
        message = request.POST.get('message') # Pesan yang dikirim
        
        # Simpan pesan ke database (model Message)
        Message.objects.create(name=name, email=email, message=message)
        
        # Render kembali halaman dengan context yang sama
        # (bisa ditambahkan pesan sukses jika diperlukan)
        return render(request, 'index.html', context=context)

    # ========================================================================
    # RENDER TEMPLATE (GET REQUEST)
    # ========================================================================
    # Jika request method adalah GET (akses biasa), render template dengan context
    return render(request, 'index.html', context=context)

def robots(request):
    """
    View untuk file robots.txt (SEO)
    
    Fungsi:
    - Menampilkan file robots.txt yang memberi instruksi ke search engine crawler
    - URL: /robots.txt
    - Content type: text/plain (bukan HTML)
    
    Args:
        request: HttpRequest object
    
    Returns:
        HttpResponse: Template robots.txt dengan content type text/plain
    """
    # Render template robots.txt dengan content type text/plain
    # Search engine akan membaca file ini untuk tahu halaman mana yang boleh di-crawl
    return render(request, 'robots.txt', content_type='text/plain')


def sitemap(request):
    """
    View untuk file sitemap.xml (SEO)
    
    Fungsi:
    - Menampilkan file sitemap.xml yang berisi daftar halaman penting
    - URL: /sitemap.xml
    - Content type: text/xml (bukan HTML)
    
    Args:
        request: HttpRequest object
    
    Returns:
        HttpResponse: Template sitemap.xml dengan content type text/xml
    """
    # Render template sitemap.xml dengan content type text/xml
    # Search engine akan membaca file ini untuk menemukan halaman penting di website
    return render(request, 'sitemap.xml', content_type='text/xml')

def register(request):
    """
    View untuk halaman registrasi/daftar akun baru
    
    Fungsi:
    - Menampilkan form registrasi (GET request)
    - Memproses data registrasi (POST request)
    - Membuat user baru dengan status user biasa (bukan staff/superuser)
    - Validasi: password match, minimal 8 karakter, username/email unik
    
    Args:
        request: HttpRequest object
    
    Returns:
        HttpResponse: Template register.html dengan form atau error messages
    """
    # ========================================================================
    # CEK APAKAH USER SUDAH LOGIN
    # ========================================================================
    # Jika user sudah login, redirect ke halaman utama
    # (tidak perlu registrasi lagi)
    if request.user.is_authenticated:
        return redirect('index')
    
    # ========================================================================
    # MENANGANI FORM SUBMISSION (POST REQUEST)
    # ========================================================================
    if request.method == 'POST':
        # Ambil data dari form registrasi
        nama = request.POST.get('nama')              # Nama (akan jadi username)
        email = request.POST.get('email')            # Email
        password = request.POST.get('password')       # Password
        confirm_password = request.POST.get('confirm_password')  # Konfirmasi password
        
        # ====================================================================
        # VALIDASI DATA
        # ====================================================================
        # List untuk menyimpan error messages
        errors = []
        
        # Validasi: Semua field harus diisi
        if not nama or not email or not password or not confirm_password:
            errors.append('Semua field harus diisi.')
        
        # Validasi: Password dan Confirm Password harus sama
        if password != confirm_password:
            errors.append('Password dan Confirm Password tidak sama.')
        
        # Validasi: Password minimal 8 karakter
        if len(password) < 8:
            errors.append('Password minimal 8 karakter.')
        
        # Validasi: Username tidak boleh duplikat
        # .filter(username=nama): cari user dengan username sama
        # .exists(): return True jika ada, False jika tidak ada
        if User.objects.filter(username=nama).exists():
            errors.append('Username sudah digunakan.')
        
        # Validasi: Email tidak boleh duplikat
        if User.objects.filter(email=email).exists():
            errors.append('Email sudah terdaftar.')
        
        # ====================================================================
        # JIKA ADA ERROR, TAMPILKAN ERROR MESSAGES
        # ====================================================================
        if errors:
            # Render template dengan error messages
            return render(request, 'register.html', {'errors': errors})
        
        # ====================================================================
        # BUAT USER BARU
        # ====================================================================
        try:
            # create_user(): method khusus untuk membuat user dengan password ter-hash
            # Password akan di-hash otomatis (tidak disimpan sebagai plain text)
            user = User.objects.create_user(
                username=nama,           # Username = nama dari form
                email=email,             # Email
                password=password,       # Password (akan di-hash otomatis)
                is_active=True,          # User aktif (bisa login)
                is_staff=False,          # Bukan staff (tidak bisa akses admin)
                is_superuser=False       # Bukan superuser (tidak punya semua permission)
            )
            
            # Tampilkan pesan sukses (akan muncul di halaman login)
            messages.success(request, 'Registrasi berhasil! Silakan login.')
            
            # Redirect ke halaman login setelah registrasi berhasil
            return redirect('login')
            
        except Exception:
            # Jika terjadi error saat membuat user, tampilkan error message
            return render(request, 'register.html', {'errors': ['Terjadi kesalahan saat membuat akun.']})
    
    # ========================================================================
    # RENDER FORM REGISTRASI (GET REQUEST)
    # ========================================================================
    # Jika request method adalah GET, tampilkan form registrasi
    return render(request, 'register.html')

def forgot_password(request):
    """
    View untuk halaman lupa password/reset password
    
    Fungsi:
    - Menampilkan form reset password (GET request)
    - Memproses reset password (POST request)
    - Mengubah password user berdasarkan email
    - Validasi: email terdaftar, password match, minimal 8 karakter
    
    Args:
        request: HttpRequest object
    
    Returns:
        HttpResponse: Template forgot_password.html dengan form atau error messages
    """
    # ========================================================================
    # CEK APAKAH USER SUDAH LOGIN
    # ========================================================================
    # Jika user sudah login, redirect ke halaman utama
    # (tidak perlu reset password)
    if request.user.is_authenticated:
        return redirect('index')
    
    # ========================================================================
    # MENANGANI FORM SUBMISSION (POST REQUEST)
    # ========================================================================
    if request.method == 'POST':
        # Ambil data dari form reset password
        email = request.POST.get('email')                    # Email user
        password_baru = request.POST.get('password_baru')    # Password baru
        confirm_password = request.POST.get('confirm_password')  # Konfirmasi password
        
        # ====================================================================
        # VALIDASI DATA
        # ====================================================================
        # List untuk menyimpan error messages
        errors = []
        
        # Validasi: Semua field harus diisi
        if not email or not password_baru or not confirm_password:
            errors.append('Semua field harus diisi.')
        
        # Validasi: Password Baru dan Confirm Password harus sama
        if password_baru != confirm_password:
            errors.append('Password Baru dan Confirm Password tidak sama.')
        
        # Validasi: Password minimal 8 karakter
        if len(password_baru) < 8:
            errors.append('Password minimal 8 karakter.')
        
        # ====================================================================
        # CEK APAKAH EMAIL TERDAFTAR
        # ====================================================================
        try:
            # Cari user berdasarkan email
            # .get(): ambil 1 user, error jika tidak ada atau lebih dari 1
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            # Jika email tidak terdaftar, tambahkan error
            errors.append('Email tidak terdaftar.')
            user = None  # Set user = None agar tidak error di bawah
        
        # ====================================================================
        # JIKA ADA ERROR, TAMPILKAN ERROR MESSAGES
        # ====================================================================
        if errors:
            # Render template dengan error messages
            return render(request, 'forgot_password.html', {'errors': errors})
        
        # ====================================================================
        # UPDATE PASSWORD USER
        # ====================================================================
        try:
            # set_password(): method untuk mengubah password dengan hash otomatis
            # Password akan di-hash sebelum disimpan (tidak disimpan sebagai plain text)
            user.set_password(password_baru)
            
            # Simpan perubahan ke database
            user.save()
            
            # Tampilkan pesan sukses (akan muncul di halaman login)
            messages.success(request, 'Password berhasil diubah! Silakan login dengan password baru.')
            
            # Redirect ke halaman login setelah password berhasil diubah
            return redirect('login')
            
        except Exception:
            # Jika terjadi error saat mengubah password, tampilkan error message
            return render(request, 'forgot_password.html', {'errors': ['Terjadi kesalahan saat mengubah password.']})
    
    # ========================================================================
    # RENDER FORM RESET PASSWORD (GET REQUEST)
    # ========================================================================
    # Jika request method adalah GET, tampilkan form reset password
    return render(request, 'forgot_password.html')

# ============================================================================
# ARTICLE VIEWS
# ============================================================================

def articles(request):
    """
    View untuk halaman list artikel (halaman khusus untuk semua artikel)
    
    Fungsi:
    - Menampilkan semua artikel aktif dalam bentuk grid
    - URL: /articles/
    """
    # ========================================================================
    # MENGAMBIL DATA ARTIKEL DARI DATABASE
    # ========================================================================
    # Article.objects: Manager untuk query database
    # .filter(is_active=True): Hanya ambil artikel yang aktif
    # Ordering sudah di-set di model Meta: ordering = ['-created']
    # Jadi hasilnya sudah terurut dari terbaru ke terlama
    articles = Article.objects.filter(is_active=True)
    
    # ========================================================================
    # MEMBUAT CONTEXT UNTUK TEMPLATE
    # ========================================================================
    # Context: Dictionary yang berisi data untuk dikirim ke template
    # Di template bisa diakses dengan {{articles}}
    context = {
        'articles': articles  # QuerySet semua artikel aktif
    }
    
    # ========================================================================
    # RENDER TEMPLATE
    # ========================================================================
    # render(): Function untuk render template HTML
    # request: HttpRequest object
    # 'articles.html': Nama template file
    # context: Data yang dikirim ke template
    return render(request, 'articles.html', context)


def article_detail(request, slug):
    """
    View untuk halaman detail artikel (halaman baca artikel lengkap)
    
    Fungsi:
    - Menampilkan artikel lengkap berdasarkan slug (dari URL)
    - Menampilkan artikel terkait di bawah artikel
    - URL: /articles/<slug>/ (contoh: /articles/cara-belajar-django/)
    
    Args:
        request: HttpRequest object
        slug: Slug artikel (dari URL, contoh: "cara-belajar-django")
    
    Returns:
        HttpResponse: Template article_detail.html dengan artikel lengkap
        atau redirect ke articles jika artikel tidak ditemukan
    """
    # ========================================================================
    # MENCARI ARTIKEL BERDASARKAN SLUG
    # ========================================================================
    try:
        # .get(): Ambil 1 artikel berdasarkan slug
        # slug=slug: Cari artikel dengan slug yang sama dengan parameter slug
        # is_active=True: Pastikan artikel aktif
        # .get() akan error jika tidak ada atau lebih dari 1
        article = Article.objects.get(slug=slug, is_active=True)
    except Article.DoesNotExist:
        # Jika artikel tidak ditemukan (slug tidak valid atau tidak aktif)
        # redirect(): Function untuk redirect ke URL lain
        # 'articles': Name dari URL pattern (bukan path)
        return redirect('articles')
    
    # ========================================================================
    # MENGAMBIL ARTIKEL TERKAIT
    # ========================================================================
    # Ambil artikel terkait dari Many-to-Many relationship
    # article.related_articles: Akses ke artikel terkait (Many-to-Many)
    # .filter(is_active=True): Hanya ambil yang aktif
    # [:3]: Maksimal 3 artikel terkait
    related_articles = article.related_articles.filter(is_active=True)[:3]
    
    # ========================================================================
    # MENGAMBIL DATA UNTUK SIDEBAR
    # ========================================================================
    # Sidebar membutuhkan metadata dan sections untuk menampilkan dengan benar
    # Ambil metadata aktif untuk logo dan title
    metadata = MetaData.objects.filter(is_active=True).first()
    
    # Ambil sections settings untuk show/hide menu items di sidebar
    sections = Sections.objects.all().first()
    
    # ========================================================================
    # MEMBUAT CONTEXT UNTUK TEMPLATE
    # ========================================================================
    context = {
        'article': article,              # Artikel yang sedang dibaca
        'related_articles': related_articles,  # List artikel terkait (maksimal 3)
        'metadata': metadata,             # Data metadata untuk sidebar (logo, dll)
        'sections': sections             # Settings untuk show/hide sections di sidebar
    }
    
    return render(request, 'article_detail.html', context)


# ============================================================================
# CUSTOM ERROR VIEWS
# ============================================================================

def error_404(request, exception):
    """
    Handler khusus untuk error 404 (halaman tidak ditemukan).
    
    - Dipanggil otomatis oleh Django ketika URL tidak cocok dengan routing apa pun.
    - Terhubung melalui variabel handler404 di portfolio/urls.py.
    - Merender template 404.html dengan status code 404 agar browser dan crawler
      mengetahui jenis error yang terjadi.
    """
    return render(request, '404.html', status=404)


def error_503(request, exception=None):
    """
    Handler untuk kondisi Service Unavailable (503).
    
    - Bisa dipanggil manual (misal saat maintenance) atau oleh middleware ketika
      response.status_code == 503.
    - exception optional karena tidak selalu ada exception yang dilempar.
    - Mengirim status 503 agar reverse proxy mengetahui layanan sedang tidak siap.
    """
    return render(request, '503.html', status=503)


def error_504(request, exception=None):
    """
    Handler untuk kondisi Gateway Timeout (504).
    
    - Dipakai ketika permintaan ke upstream terlalu lama dan ingin menampilkan
      halaman ramah pengguna.
    - exception optional agar kompatibel dengan pemanggilan dari middleware
      ataupun manual.
    - Status 504 dikirim agar log/proxy membaca error dengan benar.
    """
    return render(request, '504.html', status=504)