"""
Middleware khusus untuk mengganti response error standar (503/504)
dengan template HTML buatan kita sendiri.

- Kapan dipakai: setelah view dijalankan dan sudah menghasilkan response.
- Cara kerja: jika status code response 503 atau 504, middleware akan
  memanggil handler khusus (core.views.error_503 / error_504) sehingga
  template 503.html atau 504.html tampil sesuai desain.
- Mengapa tidak menyentuh 404: 404 sudah ditangani lewat handler khusus
  di urls.py, sehingga middleware ini fokus ke 503/504 saja.
"""

# render: dipakai fallback jika handler tidak ditemukan (seharusnya tidak terjadi)
from django.shortcuts import render
# core_views: sumber fungsi error_503/error_504 yang dipetakan di portfolio/urls.py
from core import views as core_views


class CustomErrorPageMiddleware:
    """
    Middleware post-processing untuk menangani response 503/504.
    
    - get_response: callable bawaan Django yang memproses request ke view.
    - __call__: dipanggil setiap request, menerima response dari view, lalu
      mengubahnya jika status code cocok.
    """

    def __init__(self, get_response):
        # Simpan referensi ke handler berikutnya dalam rantai middleware
        self.get_response = get_response

    def __call__(self, request):
        # Jalankan request sampai view menghasilkan response
        response = self.get_response(request)

        # Jika status code 503 (Service Unavailable), ganti dengan template 503.html
        # via handler yang sama dengan handler503 di portfolio/urls.py
        if response.status_code == 503:
            return getattr(core_views, 'error_503', lambda req, exc=None: render(req, '503.html', status=503))(request)

        # Jika status code 504 (Gateway Timeout), ganti dengan template 504.html
        # via handler yang sama dengan handler504 di portfolio/urls.py
        if response.status_code == 504:
            return getattr(core_views, 'error_504', lambda req, exc=None: render(req, '504.html', status=504))(request)

        # Untuk status code lain, kembalikan response apa adanya
        return response

