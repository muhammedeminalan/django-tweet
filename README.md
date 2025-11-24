# 🐦 Django Tweet - Twitter Klonu Sosyal Medya Uygulaması

![Django](https://img.shields.io/badge/Django-5.2.7-green.svg)
![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

Modern ve kullanıcı dostu bir Twitter benzeri sosyal medya platformu. Django framework'ü kullanılarak geliştirilmiş, tam özellikli bir tweet paylaşım ve profil yönetim sistemi.

## 📋 İçindekiler

- [Özellikler](#-özellikler)
- [Teknolojiler](#-teknolojiler)
- [Kurulum](#-kurulum)
- [Kullanım](#-kullanım)
- [Proje Yapısı](#-proje-yapısı)
- [Veritabanı Modelleri](#-veritabanı-modelleri)
- [Ekran Görüntüleri](#-ekran-görüntüleri)
- [API Endpoints](#-api-endpoints)
- [Katkıda Bulunma](#-katkıda-bulunma)
- [Lisans](#-lisans)

## ✨ Özellikler

### 🔐 Kullanıcı Yönetimi
- **Güvenli Kayıt ve Giriş Sistemi**: Django'nun yerleşik authentication sistemi ile güvenli kullanıcı yönetimi
- **Kullanıcı Profilleri**: Her kullanıcı için otomatik oluşturulan özel profil sayfaları
- **Profil Özelleştirme**: Profil fotoğrafı, biyografi, konum ve doğum tarihi bilgileri
- **Oturum Yönetimi**: Güvenli login/logout işlemleri

### 📝 Tweet Özellikleri
- **Tweet Paylaşımı**: 280 karakter sınırlı tweet oluşturma
- **Tweet Listeleme**: Tüm tweetlerin kronolojik sırayla görüntülenmesi
- **Tweet Düzenleme**: Kullanıcıların kendi tweetlerini düzenleme yetkisi
- **Tweet Silme**: Kullanıcıların kendi tweetlerini silme yetkisi
- **Zaman Damgası**: Her tweet için otomatik oluşturulma tarihi

### ❤️ Sosyal Etkileşim
- **Beğeni Sistemi**: Tweetleri beğenme ve beğeniyi geri çekme
- **Beğeni Sayısı**: Her tweet için toplam beğeni sayısı gösterimi
- **Kullanıcı Bazlı Beğeniler**: Her kullanıcının beğendiği tweetlerin takibi

### 👤 Profil Özellikleri
- **Profil Görüntüleme**: Kullanıcı bilgileri ve istatistikleri
- **Tweet İstatistikleri**: Kullanıcının toplam tweet sayısı
- **Kullanıcı Tweetleri**: Profil sayfasında kullanıcının tüm tweetlerinin listelenmesi
- **Profil Fotoğrafı**: Özelleştirilebilir profil resimleri
- **Kişisel Bilgiler**: Biyografi, konum ve doğum tarihi bilgileri

### 🎨 Kullanıcı Arayüzü
- **Responsive Tasarım**: Mobil ve masaüstü uyumlu arayüz
- **Modern Bootstrap Tema**: Bootstrap 5 ile profesyonel görünüm
- **Kullanıcı Dostu Formlar**: Kolay anlaşılır ve kullanımı rahat form yapıları
- **Hata Mesajları**: Anlaşılır ve yönlendirici hata bildirimleri

## 🛠 Teknolojiler

### Backend
- **Django 5.2.7**: Python web framework
- **SQLite**: Hafif ve hızlı veritabanı sistemi
- **Django ORM**: Güçlü nesne-ilişkisel eşleştirme
- **Django Signals**: Otomatik profil oluşturma için sinyal sistemi
- **Pillow**: Görsel dosya işleme kütüphanesi
- **WhiteNoise**: Static dosya sunumu

### Frontend
- **HTML5**: Modern web standartları
- **CSS3**: Stil ve tasarım
- **Bootstrap 5**: Responsive UI framework
- **Django Template Engine**: Dinamik sayfa oluşturma

### Güvenlik
- **Django Authentication**: Yerleşik kullanıcı doğrulama sistemi
- **CSRF Protection**: Cross-Site Request Forgery koruması
- **Password Hashing**: Güvenli şifre saklama
- **Login Required Decorators**: Sayfa erişim kontrolü

## 📦 Kurulum

### Gereksinimler

```bash
Python 3.8 veya üzeri
pip (Python paket yöneticisi)
virtualenv (önerilir)
```

### Adım Adım Kurulum

1. **Projeyi Klonlayın**
```bash
git clone https://github.com/kullaniciadi/django-tweet.git
cd django-tweet/djangotweet
```

2. **Virtual Environment Oluşturun**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Gerekli Paketleri Yükleyin**
```bash
pip install -r requirements.txt
```

Eğer `requirements.txt` dosyası yoksa, manuel olarak yükleyin:
```bash
pip install django==5.2.7
pip install pillow
pip install whitenoise
```

4. **Veritabanını Oluşturun**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Superuser (Admin) Oluşturun**
```bash
python manage.py createsuperuser
```
Kullanıcı adı, email ve şifre bilgilerini girin.

6. **Static Dosyaları Toplayın**
```bash
python manage.py collectstatic
```

7. **Sunucuyu Başlatın**
```bash
python manage.py runserver
```

8. **Uygulamayı Açın**
Tarayıcınızda şu adresi açın: `http://127.0.0.1:8000/`

## 🎯 Kullanım

### İlk Adımlar

1. **Kayıt Olun**
   - Ana sayfadan "Sign Up" butonuna tıklayın
   - Kullanıcı adı ve şifre belirleyin
   - Hesabınız otomatik olarak oluşturulacaktır

2. **Giriş Yapın**
   - "Login" sayfasından kullanıcı bilgilerinizle giriş yapın
   - Başarılı girişten sonra ana sayfaya yönlendirileceksiniz

3. **Profil Düzenleyin**
   - Sağ üst köşedeki profil menüsünden "Edit Profile" seçin
   - Profil fotoğrafı, biyografi, konum ve doğum tarihi ekleyin
   - "Save" butonu ile değişiklikleri kaydedin

4. **Tweet Paylaşın**
   - "Add Tweet" sayfasına gidin
   - 280 karaktere kadar mesaj yazın
   - "Post Tweet" ile paylaşın

5. **Tweetlerle Etkileşim**
   - Ana sayfada tüm tweetleri görün
   - Beğenmek için ❤️ ikonuna tıklayın
   - Kendi tweetlerinizi düzenleyin veya silin

### Admin Panel

Admin paneline erişmek için: `http://127.0.0.1:8000/admin/`

- Tüm kullanıcıları görüntüleme ve yönetme
- Tweetleri moderasyon
- Profil bilgilerini düzenleme
- Veritabanı yönetimi

## 📁 Proje Yapısı

```
djangotweet/
│
├── db.sqlite3                 # SQLite veritabanı dosyası
├── manage.py                  # Django yönetim scripti
│
├── djangotweet/              # Ana proje klasörü
│   ├── __init__.py
│   ├── settings.py           # Proje ayarları ve yapılandırma
│   ├── urls.py               # Ana URL yönlendirmeleri
│   ├── wsgi.py               # WSGI yapılandırması
│   └── asgi.py               # ASGI yapılandırması
│
├── tweetapp/                 # Tweet uygulaması
│   ├── __init__.py
│   ├── admin.py              # Admin panel yapılandırması
│   ├── apps.py               # Uygulama yapılandırması
│   ├── models.py             # Veritabanı modelleri (Tweet, UserProfile)
│   ├── views.py              # View fonksiyonları ve iş mantığı
│   ├── urls.py               # Uygulama URL yönlendirmeleri
│   ├── forms.py              # Django formları
│   ├── tests.py              # Test dosyaları
│   │
│   ├── migrations/           # Veritabanı migrasyonları
│   │   ├── 0001_initial.py
│   │   ├── 0002_alter_tweet_options_tweet_created_at.py
│   │   ├── 0003_tweet_user.py
│   │   ├── 0004_tweet_likes_userprofile.py
│   │   ├── 0005_userprofile_profile_picture.py
│   │   └── 0006_remove_tweet_nickname.py
│   │
│   └── templates/
│       └── tweetapp/         # Uygulama şablonları
│           ├── listtweet.html       # Tweet listesi sayfası
│           ├── addtweet.html        # Tweet ekleme sayfası
│           ├── edittweet.html       # Tweet düzenleme sayfası
│           ├── profile.html         # Profil görüntüleme sayfası
│           └── editprofile.html     # Profil düzenleme sayfası
│
├── templates/                # Global şablonlar
│   ├── base.html            # Ana template (tüm sayfalar için temel)
│   └── registration/        # Kimlik doğrulama şablonları
│       ├── login.html       # Giriş sayfası
│       └── signup.html      # Kayıt sayfası
│
├── media/                   # Kullanıcı yüklemeleri
│   └── profile_pics/        # Profil fotoğrafları
│
└── staticfiles/             # Static dosyalar (CSS, JS, images)
```

### Önemli Dosyalar

#### `models.py` - Veritabanı Modelleri
- **Tweet**: Tweet mesajları, beğeniler ve zaman damgaları
- **UserProfile**: Kullanıcı profil bilgileri ve fotoğraflar

#### `views.py` - View Fonksiyonları
- `listtweet()`: Tüm tweetleri listeler
- `addtweet()`: Yeni tweet oluşturur
- `deletetweet()`: Tweet siler
- `edittweet()`: Tweet düzenler
- `profile()`: Kullanıcı profilini gösterir
- `editprofile()`: Profil düzenleme
- `like_tweet()`: Tweet beğeni/beğenmeme işlemi

#### `forms.py` - Django Formları
- **UserProfileForm**: Profil düzenleme formu
- **EditTweetForm**: Tweet düzenleme formu

## 🗄 Veritabanı Modelleri

### Tweet Modeli

```python
class Tweet(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.CharField(max_length=280)
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(User, related_name='liked_tweets')
```

**Özellikler:**
- `user`: Tweet sahibi (Foreign Key)
- `message`: Tweet içeriği (max 280 karakter)
- `created_at`: Oluşturulma tarihi (otomatik)
- `likes`: Beğenen kullanıcılar (Many-to-Many)

**Metodlar:**
- `total_likes()`: Toplam beğeni sayısını döndürür
- `__str__()`: Tweet'in string gösterimi

### UserProfile Modeli

```python
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(max_length=500, blank=True)
    location = models.CharField(max_length=100, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profile_pics/')
    created_at = models.DateTimeField(auto_now_add=True)
```

**Özellikler:**
- `user`: Bağlı kullanıcı (One-to-One)
- `bio`: Kullanıcı biyografisi
- `location`: Konum bilgisi
- `birth_date`: Doğum tarihi
- `profile_picture`: Profil fotoğrafı
- `created_at`: Profil oluşturulma tarihi

**Signals:**
- Yeni kullanıcı oluşturulduğunda otomatik profil oluşturulur
- `post_save` sinyali ile profil otomasyonu

## 🌐 API Endpoints

### Ana Sayfalar

| URL | View | Açıklama | Method |
|-----|------|----------|--------|
| `/` | `listtweet` | Ana sayfa - tüm tweetler | GET |
| `/addtweet/` | `addtweet` | Yeni tweet ekleme | GET, POST |
| `/signup/` | `SignUpView` | Kullanıcı kaydı | GET, POST |
| `/login/` | Django Auth | Kullanıcı girişi | GET, POST |
| `/logout/` | Django Auth | Çıkış yapma | POST |

### Profil İşlemleri

| URL | View | Açıklama | Method |
|-----|------|----------|--------|
| `/profile/` | `profile` | Profil görüntüleme | GET |
| `/editprofile/` | `editprofile` | Profil düzenleme | GET, POST |

### Tweet İşlemleri

| URL | View | Açıklama | Method |
|-----|------|----------|--------|
| `/delete/<int:tweet_id>/` | `deletetweet` | Tweet silme | POST |
| `/edit/<int:tweet_id>/` | `edittweet` | Tweet düzenleme | GET, POST |
| `/like/<int:tweet_id>/` | `like_tweet` | Tweet beğenme/beğenmeme | POST |

### Yetkilendirme

🔒 **Login Gerekli**: Aşağıdaki işlemler için giriş yapılmalıdır
- Tweet ekleme
- Tweet düzenleme
- Tweet silme
- Profil görüntüleme ve düzenleme
- Tweet beğenme

## 🎨 Ekran Görüntüleri

### Ana Sayfa
Tweet listesi ve sosyal etkileşim alanı. Tüm kullanıcıların tweetlerini kronolojik sırayla görüntüleme.

### Profil Sayfası
Kullanıcı bilgileri, istatistikler ve kişisel tweetler. Profil fotoğrafı ve biyografi bilgileri.

### Tweet Ekleme
Basit ve kullanıcı dostu tweet oluşturma formu.

### Login/Signup
Güvenli ve modern kimlik doğrulama arayüzü.

## 🔧 Yapılandırma

### Settings.py Önemli Ayarlar

```python
# Güvenlik
SECRET_KEY = os.environ.get('SECRET_KEY', 'default-key')
DEBUG = os.environ.get('DEBUG', 'True') == 'True'
ALLOWED_HOSTS = ['*']

# Veritabanı
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Media Dosyaları
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Static Dosyalar
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Login Yönlendirme
LOGIN_REDIRECT_URL = '/'
```

## 🚀 Production Deployment

### Heroku Deployment

1. **Heroku CLI Kurulumu**
```bash
# Heroku'ya giriş yapın
heroku login
```

2. **Gerekli Dosyaları Oluşturun**

`Procfile`:
```
web: gunicorn djangotweet.wsgi --log-file -
```

`runtime.txt`:
```
python-3.11.0
```

`requirements.txt`:
```
Django==5.2.7
gunicorn
whitenoise
pillow
psycopg2-binary
```

3. **Deploy Edin**
```bash
heroku create your-app-name
git push heroku main
heroku run python manage.py migrate
heroku run python manage.py createsuperuser
```

### Docker ile Deployment

`Dockerfile`:
```dockerfile
FROM python:3.11
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

## 🧪 Testing

### Testleri Çalıştırma

```bash
# Tüm testler
python manage.py test

# Belirli bir uygulama
python manage.py test tweetapp

# Coverage ile
coverage run --source='.' manage.py test
coverage report
```

### Test Örnekleri

```python
from django.test import TestCase
from django.contrib.auth.models import User
from .models import Tweet

class TweetModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
    
    def test_tweet_creation(self):
        tweet = Tweet.objects.create(
            user=self.user,
            message='Test tweet'
        )
        self.assertEqual(tweet.message, 'Test tweet')
        self.assertEqual(tweet.total_likes(), 0)
```

## 🐛 Sorun Giderme

### Yaygın Hatalar

**1. Migration Hataları**
```bash
python manage.py makemigrations --empty tweetapp
python manage.py migrate --fake
```

**2. Static Dosya Problemleri**
```bash
python manage.py collectstatic --clear
python manage.py collectstatic
```

**3. Profil Fotoğrafı Yüklenemiyor**
- `MEDIA_ROOT` ve `MEDIA_URL` ayarlarını kontrol edin
- `Pillow` kütüphanesinin yüklü olduğundan emin olun
- `urls.py` dosyasında media URL yapılandırmasını kontrol edin

**4. Login Required Hataları**
- View fonksiyonlarında `@login_required` decorator'ını kontrol edin
- `LOGIN_URL` ayarını kontrol edin

## 🔄 Gelecek Geliştirmeler

- [ ] Takip sistemi (Follow/Unfollow)
- [ ] Retweet özelliği
- [ ] Yorum yapma sistemi
- [ ] Hashtag desteği
- [ ] Bildirimler sistemi
- [ ] Direkt mesajlaşma
- [ ] Arama ve filtreleme
- [ ] Email doğrulama
- [ ] Two-factor authentication
- [ ] API endpoint'leri (REST)
- [ ] Real-time güncellemeler (WebSocket)
- [ ] Trend topicler
- [ ] Gelişmiş profil analitiği

## 🤝 Katkıda Bulunma

Katkılarınızı bekliyoruz! Projeye katkıda bulunmak için:

1. Bu repository'yi fork edin
2. Yeni bir branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Değişikliklerinizi commit edin (`git commit -m 'Add some amazing feature'`)
4. Branch'inizi push edin (`git push origin feature/amazing-feature`)
5. Pull Request oluşturun

### Katkı Kuralları

- Kod yazarken PEP 8 standartlarına uyun
- Yeni özellikler için test yazın
- Commit mesajlarını açıklayıcı yazın
- Dokümantasyonu güncelleyin

## 📝 Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için `LICENSE` dosyasına bakın.

## 👨‍💻 Geliştirici

**Projeyi Geliştiren**: [Adınız]
**İletişim**: [Email Adresiniz]
**GitHub**: [GitHub Profiliniz]

## 🙏 Teşekkürler

- Django topluluğuna harika framework için
- Bootstrap ekibine responsive tasarım framework'ü için
- Tüm katkıda bulunanlara

## 📚 Kaynaklar

- [Django Dokümantasyonu](https://docs.djangoproject.com/)
- [Bootstrap Dokümantasyonu](https://getbootstrap.com/)
- [Python Dokümantasyonu](https://docs.python.org/3/)
- [Django Tutorial](https://docs.djangoproject.com/en/5.2/intro/tutorial01/)

---

⭐ Bu projeyi beğendiyseniz yıldız vermeyi unutmayın!

🐛 Hata bildirmek veya öneride bulunmak için [Issues](../../issues) sayfasını kullanın.
