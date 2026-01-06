# ============================================================================
# URL CONFIGURATION UNTUK APLIKASI CORE
# ============================================================================
# File ini mendefinisikan semua URL routing untuk aplikasi core
# Setiap URL akan di-map ke view function yang sesuai

# Import fungsi path untuk membuat URL pattern
from django.urls import path
# Import views dari aplikasi core (file views.py)
from . import views
# Import settings untuk konfigurasi Django
from django.conf import settings
# Import static untuk serve file static di development
from django.conf.urls.static import static
# Import auth views dari Django untuk login/logout
from django.contrib.auth import views as auth_views


# ============================================================================
# URL PATTERNS
# ============================================================================
# urlpatterns: list yang berisi semua URL pattern
# Format: path('url-path/', view_function, name='url_name')
urlpatterns = [
    # ========================================================================
    # Halaman Utama
    # ========================================================================
    # URL: / (root)
    # View: index function dari views.py
    # Name: 'index' (untuk referensi di template: {% url 'index' %})
    path('', views.index, name='index'),
    
    # ========================================================================
    # SEO Files
    # ========================================================================
    # URL: /robots.txt
    # View: robots function dari views.py
    # Name: 'robots' (untuk referensi di template: {% url 'robots' %})
    # Fungsi: Menampilkan file robots.txt untuk SEO
    path('robots.txt', views.robots, name='robots'),
    
    # URL: /sitemap.xml
    # View: sitemap function dari views.py
    # Name: 'sitemap' (untuk referensi di template: {% url 'sitemap' %})
    # Fungsi: Menampilkan file sitemap.xml untuk SEO
    path('sitemap.xml', views.sitemap, name='sitemap'),
    
    # ========================================================================
    # Authentication URLs (Login & Logout)
    # ========================================================================
    # URL: /login/
    # View: LoginView dari Django (built-in view)
    # Template: login.html
    # Name: 'login' (untuk referensi di template: {% url 'login' %})
    # Fungsi: Menampilkan form login dan memproses autentikasi
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    
    # URL: /logout/
    # View: LogoutView dari Django (built-in view)
    # next_page: 'login' (redirect ke halaman login setelah logout)
    # Name: 'logout' (untuk referensi di template: {% url 'logout' %})
    # Fungsi: Logout user dan redirect ke halaman login
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    
    # ========================================================================
    # Registration & Password Reset URLs
    # ========================================================================
    # URL: /register/
    # View: register function dari views.py
    # Name: 'register' (untuk referensi di template: {% url 'register' %})
    # Fungsi: Menampilkan form registrasi dan membuat user baru
    path('register/', views.register, name='register'),
    
    # URL: /forgot-password/
    # View: forgot_password function dari views.py
    # Name: 'forgot_password' (untuk referensi di template: {% url 'forgot_password' %})
    # Fungsi: Menampilkan form reset password dan mengubah password user
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    
    # ========================================================================
    # ARTICLES URLs
    # ========================================================================
    # URL: /articles/
    # View: articles function dari views.py
    # Name: 'articles' (untuk referensi di template: {% url 'articles' %})
    # Fungsi: Menampilkan halaman list semua artikel (halaman khusus)
    path('articles/', views.articles, name='articles'),
    
    # URL: /articles/<slug>/
    # View: article_detail function dari views.py
    # Name: 'article_detail' (untuk referensi di template: {% url 'article_detail' article.slug %})
    # Fungsi: Menampilkan halaman detail artikel lengkap
    # <slug:slug>: URL converter untuk slug (contoh: /articles/cara-belajar-django/)
    # slug akan dikirim sebagai parameter ke view function
    path('articles/<slug:slug>/', views.article_detail, name='article_detail'),
]

# ============================================================================
# NOTE: Routing media files dipusatkan di `portfolio/urls.py`
# ============================================================================
# Di file root URL (`portfolio/urls.py`) sudah ada:
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT, insecure=True)
# sehingga:
#   - Semua URL `/media/...` sudah diarahkan ke folder `MEDIA_ROOT`
#   - Berfungsi baik saat DEBUG=True maupun DEBUG=False (hanya untuk runserver)
#
# Di sini TIDAK perlu menambahkan lagi `urlpatterns += static(...)` untuk media,
# karena akan membuat dua pola URL `/media/` dan dapat menyebabkan konflik
# saat DEBUG=False (pola pertama dengan `insecure=False` akan selalu mengembalikan 404).
