# ============================================================================
# MODELS - DATABASE SCHEMA DEFINITION
# ============================================================================
# File ini mendefinisikan struktur database (tabel) untuk aplikasi portfolio
# Setiap class Model = 1 tabel di database
# Setiap field = 1 kolom di tabel

from django.db import models


# ============================================================================
# METADATA MODEL
# ============================================================================
class MetaData(models.Model):
    """
    Model untuk menyimpan metadata website (SEO & branding)
    
    Field:
    - title: Judul website (untuk <title> tag)
    - description: Deskripsi website (untuk meta description)
    - keywords: Keywords website (untuk meta keywords)
    - logo_charecter: Karakter/logo untuk ditampilkan di sidebar
    - is_active: Status aktif/tidak aktif (hanya 1 yang aktif)
    
    Digunakan di: Template index.html (head section)
    """
    # CharField: Field untuk teks pendek (max 255 karakter)
    # null=True: Boleh NULL di database
    # blank=True: Boleh kosong di form/admin
    title = models.CharField(max_length=255, null=True, blank=True)
    
    # TextField: Field untuk teks panjang (tidak ada batas)
    description = models.TextField(null=True, blank=True)
    keywords = models.TextField(null=True, blank=True)
    logo_charecter = models.TextField(null=True, blank=True)
    
    # BooleanField: Field untuk True/False
    # default=True: Default value adalah True
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        """
        Method untuk representasi string dari object
        Digunakan di Django admin dan shell
        """
        return f'{self.title}'

# ============================================================================
# HERO MODEL
# ============================================================================
class Hero(models.Model):
    """
    Model untuk Hero Section (bagian atas halaman utama)
    
    Field:
    - greeting: Teks greeting (contoh: "Hello I'm")
    - full_name: Nama lengkap
    - title: Job title/position
    - bio: Bio/deskripsi singkat
    - is_active: Status aktif/tidak aktif (hanya 1 yang aktif)
    
    Digunakan di: Template hero.html
    """
    # default="Hello I'm": Default value jika tidak diisi
    greeting = models.CharField(max_length=255, default="Hello I'm", null=True, blank=True)
    full_name = models.CharField(max_length=255, null=True, blank=True)
    title = models.CharField(max_length=255, null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        """
        Override method save() untuk memastikan hanya 1 Hero yang aktif
        
        Logika:
        - Jika Hero ini di-set aktif (is_active=True)
        - Maka semua Hero lain di-set tidak aktif (is_active=False)
        - exclude(pk=self.pk): Kecuali Hero yang sedang di-save
        """
        if self.is_active:
            # Set semua Hero lain menjadi tidak aktif
            Hero.objects.exclude(pk=self.pk).update(is_active=False)
        # Panggil method save() dari parent class (Model)
        super(Hero, self).save(*args, **kwargs)

    def __str__(self):
        return f'{self.greeting} {self.full_name} {self.title}'
    
# ============================================================================
# ABOUT MODEL
# ============================================================================
class About(models.Model):
    """
    Model untuk About Section (tentang saya)
    
    Field:
    - about: Teks tentang saya
    - avatar: Foto profil (ImageField)
    - is_active: Status aktif/tidak aktif (hanya 1 yang aktif)
    
    Digunakan di: Template about.html
    """
    about = models.TextField(null=True, blank=True)
    # ImageField: Field untuk upload gambar
    # File akan disimpan di MEDIA_ROOT (folder media/)
    avatar = models.ImageField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        """
        Override method save() untuk memastikan hanya 1 About yang aktif
        Sama seperti Hero model
        """
        if self.is_active:
            About.objects.exclude(pk=self.pk).update(is_active=False)
        super(About, self).save(*args, **kwargs)
    
    def __str__(self):
        # [:50]: Ambil 50 karakter pertama
        return f'{self.about[:50]}...'
    
# ============================================================================
# PROJECT MODEL
# ============================================================================
class Project(models.Model):
    """
    Model untuk Project/Portfolio (proyek yang pernah dikerjakan)
    
    Field:
    - title: Judul project
    - description: Deskripsi project
    - image: Screenshot/gambar project
    - demo_url: URL demo project (live)
    - source_url: URL source code (GitHub)
    - skill: Many-to-Many relationship dengan Skill (bisa banyak skill)
    - is_active: Status aktif/tidak aktif
    - ordering_index: Urutan tampil (untuk sorting)
    - created: Tanggal dibuat (otomatis)
    
    Digunakan di: Template projects.html
    """
    title = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    image = models.ImageField(null=True, blank=True)
    # URLField: Field untuk URL (validasi format URL)
    demo_url = models.URLField(null=True, blank=True)
    source_url = models.URLField(default='https://github.com/', null=True, blank=True)
    
    # ManyToManyField: Relasi banyak-ke-banyak dengan Skill
    # Satu project bisa punya banyak skill, satu skill bisa dipakai banyak project
    # blank=True: Boleh tidak memilih skill
    skill = models.ManyToManyField('Skill', blank=True)
    
    is_active = models.BooleanField(default=True)
    
    # IntegerField: Field untuk angka bulat
    # ordering_index: Untuk mengatur urutan tampil
    ordering_index = models.IntegerField(null=True, blank=True)
    
    # DateTimeField: Field untuk tanggal & waktu
    # auto_now_add=True: Otomatis set waktu saat pertama dibuat
    created = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    class Meta:
        """
        Meta class: Konfigurasi tambahan untuk model
        ordering: Urutan default saat query (sorting)
        - ordering_index: Sort berdasarkan ordering_index (ascending)
        - -created: Jika ordering_index sama, sort berdasarkan created (descending)
        """
        ordering = ['ordering_index', '-created']
    
    def __str__(self):
        return f'{self.title}'

# ============================================================================
# SKILL GROUP MODEL
# ============================================================================
class SlkillGroup(models.Model):
    """
    Model untuk Group/Kategori Skill (contoh: Frontend, Backend, Tools)
    
    Field:
    - title: Nama group (contoh: "Frontend", "Backend")
    - is_active: Status aktif/tidak aktif
    
    Digunakan di: Template skills.html (untuk grouping skill)
    """
    title = models.CharField(max_length=255, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f'{self.title}'


# ============================================================================
# SKILL MODEL
# ============================================================================
class Skill(models.Model):
    """
    Model untuk Skill (kemampuan teknis)
    
    Field:
    - title: Nama skill (contoh: "Python", "JavaScript")
    - icon: SVG icon untuk skill (dalam format text/SVG)
    - group: ForeignKey ke SkillGroup (skill ini termasuk group mana)
    - is_active: Status aktif/tidak aktif
    
    Relasi:
    - Many-to-Many dengan Project (satu skill bisa dipakai banyak project)
    
    Digunakan di: Template skills.html
    """
    title = models.CharField(max_length=255, null=True, blank=True)
    # TextField untuk menyimpan SVG icon (dalam format text)
    icon = models.TextField(null=True, blank=True)
    
    # ForeignKey: Relasi banyak-ke-satu dengan SkillGroup
    # on_delete=models.SET_NULL: Jika SkillGroup dihapus, group di-set NULL
    # related_name: Tidak perlu (karena tidak ada reverse relation)
    group = models.ForeignKey(SlkillGroup, on_delete=models.SET_NULL, null=True, blank=True)
    
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f'{self.title}'

# ============================================================================
# PROCESS MODEL
# ============================================================================
class Process(models.Model):
    """
    Model untuk Process Section (cara kerja/proses)
    
    Field:
    - description: Deskripsi proses
    - is_active: Status aktif/tidak aktif
    
    Relasi:
    - One-to-Many dengan Step (satu Process punya banyak Step)
    
    Digunakan di: Template process.html
    """
    description = models.TextField(max_length=255, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f'{self.description[:50]}'


# ============================================================================
# STEP MODEL
# ============================================================================
class Step(models.Model):
    """
    Model untuk Step (langkah-langkah dalam Process)
    
    Field:
    - title: Judul step
    - description: Deskripsi step
    - process: ForeignKey ke Process (step ini termasuk process mana)
    - is_active: Status aktif/tidak aktif
    
    Relasi:
    - Many-to-One dengan Process (banyak Step punya 1 Process)
    
    Digunakan di: Template process.html
    """
    title = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    
    # ForeignKey dengan related_name='steps'
    # related_name: Untuk akses reverse (process.steps.all())
    # on_delete=models.SET_NULL: Jika Process dihapus, process di-set NULL
    process = models.ForeignKey(Process, related_name='steps', on_delete=models.SET_NULL, null=True, blank=True)
    
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f'{self.title}'
    
# ============================================================================
# GET IN TOUCH MODEL
# ============================================================================
class GetInTouch(models.Model):
    """
    Model untuk Contact/Get In Touch Section
    
    Field:
    - title: Judul section
    - description: Deskripsi section
    - is_active: Status aktif/tidak aktif
    
    Relasi:
    - One-to-Many dengan InfoItem (satu GetInTouch punya banyak InfoItem)
    - One-to-Many dengan SocialLink (satu GetInTouch punya banyak SocialLink)
    
    Digunakan di: Template contact.html
    """
    title = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f'{self.title}'


# ============================================================================
# INFO ITEM MODEL
# ============================================================================
class InfoItem(models.Model):
    """
    Model untuk Info Item (informasi kontak: email, phone, location, dll)
    
    Field:
    - key: Label (contoh: "Email", "Phone", "Location")
    - value: Nilai (contoh: "email@example.com", "+62 123 456 789")
    - link: URL jika ada (contoh: mailto:email@example.com)
    - icon: SVG icon untuk info item
    - get_in_touch: ForeignKey ke GetInTouch
    - is_active: Status aktif/tidak aktif
    
    Relasi:
    - Many-to-One dengan GetInTouch (banyak InfoItem punya 1 GetInTouch)
    
    Digunakan di: Template contact.html
    """
    key = models.CharField(max_length=255, null=True, blank=True)
    value = models.TextField(null=True, blank=True)
    link = models.URLField(null=True, blank=True)
    icon = models.TextField(null=True, blank=True)
    
    # related_name='info_items': Untuk akses reverse (get_in_touch.info_items.all())
    get_in_touch = models.ForeignKey(GetInTouch, related_name='info_items', on_delete=models.SET_NULL, null=True, blank=True)
    
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f'{self.key}'


# ============================================================================
# SOCIAL LINK MODEL
# ============================================================================
class SocialLink(models.Model):
    """
    Model untuk Social Media Links (GitHub, LinkedIn, Instagram, dll)
    
    Field:
    - title: Nama social media (contoh: "GitHub", "LinkedIn")
    - link: URL ke profil social media
    - icon: SVG icon untuk social media
    - get_in_touch: ForeignKey ke GetInTouch
    - is_active: Status aktif/tidak aktif
    
    Relasi:
    - Many-to-One dengan GetInTouch (banyak SocialLink punya 1 GetInTouch)
    
    Digunakan di: Template contact.html
    """
    title = models.CharField(max_length=255, null=True, blank=True)
    link = models.URLField(null=True, blank=True)
    icon = models.TextField(null=True, blank=True)
    
    # related_name='social_links': Untuk akses reverse (get_in_touch.social_links.all())
    get_in_touch = models.ForeignKey(GetInTouch, related_name='social_links', on_delete=models.SET_NULL, null=True, blank=True)
    
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f'{self.title}'
    
# ============================================================================
# SECTIONS MODEL
# ============================================================================
class Sections(models.Model):
    """
    Model untuk mengontrol visibility (tampil/sembunyi) section di website
    
    Field (semua Boolean):
    - about_me: Tampilkan/sembunyikan About section
    - projects: Tampilkan/sembunyikan Projects section
    - skills: Tampilkan/sembunyikan Skills section
    - process: Tampilkan/sembunyikan Process section
    - get_in_touch: Tampilkan/sembunyikan Contact section
    - articles: Tampilkan/sembunyikan Articles section
    
    Digunakan di: Template index.html (untuk conditional rendering)
    """
    about_me = models.BooleanField(default=True)
    projects = models.BooleanField(default=True)
    skills = models.BooleanField(default=True)
    process = models.BooleanField(default=True)
    get_in_touch = models.BooleanField(default=True)
    # Articles: Toggle untuk show/hide Articles section di homepage
    articles = models.BooleanField(default=True)

    class Meta:
        """
        Meta class: Konfigurasi untuk Django admin
        verbose_name: Nama singular di admin
        verbose_name_plural: Nama plural di admin
        """
        verbose_name = 'Sections'
        verbose_name_plural = 'Sections'


# ============================================================================
# MESSAGE MODEL
# ============================================================================
class Message(models.Model):
    """
    Model untuk menyimpan pesan dari form "Send Message" di contact section
    
    Field:
    - name: Nama pengirim
    - email: Email pengirim
    - message: Isi pesan
    - created: Tanggal & waktu pesan dikirim (otomatis)
    
    Digunakan di: View index() untuk menyimpan pesan dari form
    """
    name = models.CharField(max_length=255, null=True, blank=True)
    # EmailField: Field khusus untuk email (validasi format email)
    email = models.EmailField(null=True, blank=True)
    message = models.TextField(null=True, blank=True)
    
    # auto_now_add=True: Otomatis set waktu saat pertama dibuat
    # Tidak ada null=True karena created selalu ada (wajib)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name}'
    
# ============================================================================
# ARTICLE MODEL
# ============================================================================
class Article(models.Model):
    """
    Model untuk Artikel/Blog Post
    
    Model ini akan membuat tabel 'core_article' di database
    Setiap field = 1 kolom di tabel
    """
    
    # Field: Judul artikel
    # CharField: Untuk teks pendek (max 255 karakter)
    # null=True: Boleh NULL di database
    # blank=True: Boleh kosong di form/admin
    title = models.CharField(max_length=255, null=True, blank=True)
    
    # Field: Slug (URL-friendly version dari title)
    # Contoh: "Cara Belajar Django" → "cara-belajar-django"
    # SlugField: Field khusus untuk slug (validasi format URL)
    # unique=True: Setiap artikel harus punya slug unik (tidak boleh duplikat)
    # unique penting karena slug digunakan di URL
    slug = models.SlugField(max_length=255, unique=True, null=True, blank=True)
    
    # Field: Gambar utama artikel
    # ImageField: Field untuk upload gambar
    # File akan disimpan di folder MEDIA_ROOT (folder media/)
    featured_image = models.ImageField(null=True, blank=True)
    
    # Field: Ringkasan artikel (untuk ditampilkan di card homepage)
    # TextField: Untuk teks panjang (tidak ada batas karakter)
    excerpt = models.TextField(null=True, blank=True)
    
    # Field: Isi artikel lengkap (HTML content)
    # TextField: Untuk content panjang (bisa berisi HTML)
    content = models.TextField(null=True, blank=True)
    
    # Field: Tanggal dibuat (otomatis)
    # DateTimeField: Field untuk tanggal & waktu
    # auto_now_add=True: Otomatis set waktu saat pertama dibuat
    # Tidak bisa diubah manual
    created = models.DateTimeField(auto_now_add=True)
    
    # Field: Tanggal diupdate (otomatis)
    # auto_now=True: Otomatis update waktu setiap kali di-save
    updated = models.DateTimeField(auto_now=True)
    
    # Field: Status aktif/tidak aktif
    # BooleanField: True/False
    # default=True: Default value adalah True (aktif)
    is_active = models.BooleanField(default=True)
    
    # Field: Artikel terkait (Many-to-Many relationship)
    # ManyToManyField('self'): Relasi dengan Article sendiri
    # blank=True: Boleh tidak memilih artikel terkait
    # symmetrical=False: Jika A terkait dengan B, B tidak otomatis terkait dengan A
    # related_name='related_to': Untuk akses reverse (bisa diabaikan)
    related_articles = models.ManyToManyField('self', blank=True, symmetrical=False, related_name='related_to')
    
    class Meta:
        """
        Meta class: Konfigurasi tambahan untuk model
        ordering: Urutan default saat query (sorting)
        ['-created']: Urutkan berdasarkan created DESCENDING (terbaru dulu)
        Tanda minus (-) = descending
        """
        ordering = ['-created']
    
    def __str__(self):
        """
        Method untuk representasi string dari object
        Digunakan di Django admin dan shell
        """
        return f'{self.title}'
    
    def save(self, *args, **kwargs):
        """
        Override method save() untuk auto-generate slug dari title
        
        Logika:
        - Jika slug kosong DAN title ada
        - Maka generate slug dari title menggunakan slugify()
        - slugify() mengubah "Cara Belajar Django" → "cara-belajar-django"
        """
        if not self.slug and self.title:
            # Import slugify di sini untuk avoid circular import
            from django.utils.text import slugify
            # Generate slug dari title
            self.slug = slugify(self.title)
        # Panggil method save() dari parent class (Model)
        super().save(*args, **kwargs)
        
# ============================================================================
# ARTICLE IMAGE MODEL
# ============================================================================
class ArticleImage(models.Model):
    """
    Model untuk gambar di dalam artikel (gambar opsional di setiap h2)
    
    Field:
    - article: ForeignKey ke Article
    - image: Gambar
    - caption: Caption untuk gambar (opsional)
    - order: Urutan tampil (untuk sorting)
    """
    article = models.ForeignKey(Article, related_name='images', on_delete=models.CASCADE, null=True, blank=True)
    image = models.ImageField(null=True, blank=True)
    caption = models.CharField(max_length=255, null=True, blank=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', 'id']
    
    def __str__(self):
        return f'Image for {self.article.title}'