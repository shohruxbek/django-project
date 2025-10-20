# Django REST Framework - Blog API Loyihasi

Bu loyiha Django REST Framework (DRF) ni o'rganish uchun yaratilgan oddiy Blog API loyihasidir.

## 📚 Loyiha haqida

Bu loyihada quyidagi funksiyalar mavjud:
- ✅ Blog postlarini yaratish, o'qish, yangilash va o'chirish (CRUD)
- ✅ Postlarga izoh qoldirish
- ✅ Token autentifikatsiya
- ✅ Ruxsatlar tizimi (faqat muallif o'z postini tahrirlashi mumkin)
- ✅ Qidiruv va filtrlash
- ✅ Pagination (sahifalash)
- ✅ Postlarni nashr qilish/nashrdan olib tashlash

## 🛠 Texnologiyalar

- Python 3.12+
- Django 5.2.7
- Django REST Framework 3.16.1
- SQLite (ma'lumotlar bazasi)

## 📦 O'rnatish

### 1. Loyihani klonlash
```bash
cd /Users/shohruxbek/Desktop/pythonproject
```

### 2. Virtual muhit yaratish va faollashtirish
```bash
python3 -m venv venv
source venv/bin/activate  # MacOS/Linux
# yoki
venv\Scripts\activate  # Windows
```

### 3. Kerakli paketlarni o'rnatish
```bash
pip install -r requirements.txt
```

### 4. Ma'lumotlar bazasini yaratish
```bash
python manage.py migrate
```

### 5. Superuser yaratish
```bash
python manage.py createsuperuser
```

### 6. Serverni ishga tushirish
```bash
python manage.py runserver
```

Server `http://127.0.0.1:8000/` manzilida ishga tushadi.

## 🔗 API Endpoints

### Authentication
- `POST /api/token/` - Token olish (login)

### Posts
- `GET /api/posts/` - Barcha postlarni ko'rish
- `POST /api/posts/` - Yangi post yaratish (autentifikatsiya kerak)
- `GET /api/posts/{id}/` - Bitta postni ko'rish
- `PUT /api/posts/{id}/` - Postni yangilash (faqat muallif)
- `PATCH /api/posts/{id}/` - Postni qisman yangilash (faqat muallif)
- `DELETE /api/posts/{id}/` - Postni o'chirish (faqat muallif)
- `POST /api/posts/{id}/publish/` - Postni nashr qilish (faqat muallif)
- `POST /api/posts/{id}/unpublish/` - Postni nashrdan olib tashlash (faqat muallif)
- `GET /api/posts/{id}/comments/` - Post izohlarini ko'rish

### Comments
- `GET /api/comments/` - Barcha izohlarni ko'rish
- `POST /api/comments/` - Yangi izoh yaratish (autentifikatsiya kerak)
- `GET /api/comments/{id}/` - Bitta izohni ko'rish
- `PUT /api/comments/{id}/` - Izohni yangilash (faqat muallif)
- `PATCH /api/comments/{id}/` - Izohni qisman yangilash (faqat muallif)
- `DELETE /api/comments/{id}/` - Izohni o'chirish (faqat muallif)

### Admin Panel
- `http://127.0.0.1:8000/admin/` - Django admin panel

## 📖 Qo'llanma

### 1. Token olish
```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "your_username", "password": "your_password"}'
```

Javob:
```json
{
  "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
}
```

### 2. Post yaratish
```bash
curl -X POST http://127.0.0.1:8000/api/posts/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Mening birinchi postim",
    "content": "Bu juda qiziqarli post!",
    "published": true
  }'
```

### 3. Barcha postlarni ko'rish
```bash
curl http://127.0.0.1:8000/api/posts/
```

### 4. Postni qidirish
```bash
curl "http://127.0.0.1:8000/api/posts/?search=django"
```

### 5. Postlarni filtrlash
```bash
curl "http://127.0.0.1:8000/api/posts/?published=true"
```

### 6. Izoh qoldirish
```bash
curl -X POST http://127.0.0.1:8000/api/comments/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "post": 1,
    "text": "Ajoyib post!"
  }'
```

## 🎓 O'rganish uchun

Agar siz DRF ni o'rganmoqchi bo'lsangiz, `DARSLIK.md` faylini o'qing. U yerda bosqichma-bosqich qo'llanma mavjud.

## 📁 Loyiha strukturasi

```
pythonproject/
├── blog/                      # Blog aplikatsiyasi
│   ├── migrations/           # Ma'lumotlar bazasi migratsiyalari
│   ├── __init__.py
│   ├── admin.py             # Admin panel sozlamalari
│   ├── apps.py
│   ├── models.py            # Ma'lumotlar modellari (Post, Comment)
│   ├── permissions.py       # Ruxsatlar
│   ├── serializers.py       # DRF serializers
│   ├── tests.py
│   ├── urls.py              # Blog URL routing
│   └── views.py             # API views (ViewSets)
├── blog_api/                 # Asosiy loyiha sozlamalari
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py          # Loyiha sozlamalari
│   ├── urls.py              # Asosiy URL routing
│   └── wsgi.py
├── venv/                     # Virtual muhit
├── manage.py                 # Django boshqaruv skripti
├── requirements.txt          # Python paketlar ro'yxati
├── README.md                 # Bu fayl
└── DARSLIK.md               # Bosqichma-bosqich darslik
```

## 🔍 Muhim fayllar

- **models.py** - Post va Comment modellari
- **serializers.py** - Ma'lumotlarni JSON formatga o'tkazish
- **views.py** - API mantiq va ViewSets
- **permissions.py** - Ruxsatlar tizimi
- **urls.py** - API endpoints routing

## 💡 Keyingi qadamlar

1. Postman yoki Insomnia orqali API ni sinab ko'ring
2. Frontend yaratib, API bilan bog'lang
3. Testlar yozing
4. Deployment qiling (Heroku, DigitalOcean, AWS)

## 📞 Yordam

Agar savollaringiz bo'lsa, `DARSLIK.md` faylini o'qing yoki Django REST Framework rasmiy hujjatlariga murojaat qiling: https://www.django-rest-framework.org/

## 📝 Litsenziya

Bu loyiha o'quv maqsadida yaratilgan va erkin foydalanish uchun ochiq.

