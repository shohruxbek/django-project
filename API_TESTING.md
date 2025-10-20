# API Testing - Amaliy Qo'llanma

Bu qo'llanmada siz yaratilgan Blog API ni qanday test qilishni o'rganasiz.

## 🚀 Boshlash

### 1. Serverni ishga tushirish

```bash
source venv/bin/activate
python manage.py runserver
```

Server `http://127.0.0.1:8000/` da ishga tushadi.

### 2. Test ma'lumotlarini yaratish

Agar test ma'lumotlari yo'q bo'lsa:

```bash
python test_api.py
```

Bu buyruq quyidagilarni yaratadi:
- 2 ta foydalanuvchi (admin va john)
- 3 ta post
- 3 ta izoh
- Har bir foydalanuvchi uchun token

## 🔐 Authentication - Autentifikatsiya

### Token olish

**So'rov:**
```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

**Javob:**
```json
{
  "token": "bd13793c76941868e2d07369a1a6f04bea44ab8c"
}
```

### Token bilan so'rov yuborish

Har bir so'rovda `Authorization` header qo'shing:

```bash
curl -H "Authorization: Token YOUR_TOKEN" \
  http://127.0.0.1:8000/api/posts/
```

## 📝 Posts API

### 1. Barcha postlarni ko'rish (GET)

```bash
curl http://127.0.0.1:8000/api/posts/
```

**Javob:**
```json
{
  "count": 3,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Django REST Framework ga kirish",
      "author": {
        "id": 1,
        "username": "admin",
        "email": "admin@example.com"
      },
      "created_at": "2025-10-20T08:21:48.093821Z",
      "updated_at": "2025-10-20T08:21:48.093828Z",
      "published": true,
      "comments_count": 2
    }
  ]
}
```

### 2. Bitta postni ko'rish (GET)

```bash
curl http://127.0.0.1:8000/api/posts/1/
```

### 3. Yangi post yaratish (POST)

**Autentifikatsiya kerak!**

```bash
curl -X POST http://127.0.0.1:8000/api/posts/ \
  -H "Authorization: Token bd13793c76941868e2d07369a1a6f04bea44ab8c" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Yangi post",
    "content": "Bu mening yangi postim!",
    "published": true
  }'
```

### 4. Postni yangilash (PUT)

**Faqat muallif yangilashi mumkin!**

```bash
curl -X PUT http://127.0.0.1:8000/api/posts/1/ \
  -H "Authorization: Token bd13793c76941868e2d07369a1a6f04bea44ab8c" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Yangilangan sarlavha",
    "content": "Yangilangan mazmun",
    "published": true
  }'
```

### 5. Postni qisman yangilash (PATCH)

```bash
curl -X PATCH http://127.0.0.1:8000/api/posts/1/ \
  -H "Authorization: Token bd13793c76941868e2d07369a1a6f04bea44ab8c" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Faqat sarlavhani yangiladim"
  }'
```

### 6. Postni o'chirish (DELETE)

**Faqat muallif o'chirishi mumkin!**

```bash
curl -X DELETE http://127.0.0.1:8000/api/posts/1/ \
  -H "Authorization: Token bd13793c76941868e2d07369a1a6f04bea44ab8c"
```

### 7. Postni nashr qilish (Custom Action)

```bash
curl -X POST http://127.0.0.1:8000/api/posts/3/publish/ \
  -H "Authorization: Token bd13793c76941868e2d07369a1a6f04bea44ab8c"
```

### 8. Postni nashrdan olib tashlash

```bash
curl -X POST http://127.0.0.1:8000/api/posts/1/unpublish/ \
  -H "Authorization: Token bd13793c76941868e2d07369a1a6f04bea44ab8c"
```

### 9. Post izohlarini ko'rish

```bash
curl http://127.0.0.1:8000/api/posts/1/comments/
```

## 💬 Comments API

### 1. Barcha izohlarni ko'rish

```bash
curl http://127.0.0.1:8000/api/comments/
```

### 2. Yangi izoh yaratish

**Autentifikatsiya kerak!**

```bash
curl -X POST http://127.0.0.1:8000/api/comments/ \
  -H "Authorization: Token 2b2fb0988feded363a2613a8736f3ac8efaf1ed5" \
  -H "Content-Type: application/json" \
  -d '{
    "post": 1,
    "text": "Juda foydali post edi!"
  }'
```

### 3. Izohni yangilash

**Faqat muallif yangilashi mumkin!**

```bash
curl -X PATCH http://127.0.0.1:8000/api/comments/1/ \
  -H "Authorization: Token 2b2fb0988feded363a2613a8736f3ac8efaf1ed5" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Yangilangan izoh"
  }'
```

### 4. Izohni o'chirish

```bash
curl -X DELETE http://127.0.0.1:8000/api/comments/1/ \
  -H "Authorization: Token 2b2fb0988feded363a2613a8736f3ac8efaf1ed5"
```

## 🔍 Filtering va Searching

### 1. Nashr qilingan postlarni filtrlash

```bash
curl "http://127.0.0.1:8000/api/posts/?published=true"
```

### 2. Muallif bo'yicha filtrlash

```bash
curl "http://127.0.0.1:8000/api/posts/?author=1"
```

### 3. Qidiruv

```bash
curl "http://127.0.0.1:8000/api/posts/?search=django"
```

### 4. Tartiblash

```bash
curl "http://127.0.0.1:8000/api/posts/?ordering=-created_at"
```

### 5. Bir nechta filtrni birlashtirish

```bash
curl "http://127.0.0.1:8000/api/posts/?published=true&search=python&ordering=-created_at"
```

## 🌐 Brauzerda test qilish

DRF ning ajoyib xususiyati - siz API ni brauzerda ham test qila olasiz!

1. Brauzerda oching: `http://127.0.0.1:8000/api/posts/`
2. O'ng yuqori burchakda "Log in" tugmasini bosing
3. Username va parolni kiriting (admin / admin123)
4. Endi siz POST, PUT, DELETE operatsiyalarini bajarishingiz mumkin!

## 📱 Postman bilan test qilish

### 1. Postman ni o'rnatish

[Postman](https://www.postman.com/downloads/) ni yuklab oling.

### 2. Collection yaratish

1. Postman ni oching
2. "New Collection" tugmasini bosing
3. Nom bering: "Blog API"

### 3. Request qo'shish

#### Token olish
- Method: POST
- URL: `http://127.0.0.1:8000/api/token/`
- Body (raw, JSON):
```json
{
  "username": "admin",
  "password": "admin123"
}
```

#### Postlarni ko'rish
- Method: GET
- URL: `http://127.0.0.1:8000/api/posts/`

#### Post yaratish
- Method: POST
- URL: `http://127.0.0.1:8000/api/posts/`
- Headers:
  - Key: `Authorization`
  - Value: `Token YOUR_TOKEN`
- Body (raw, JSON):
```json
{
  "title": "Postman dan yaratilgan post",
  "content": "Bu post Postman orqali yaratildi!",
  "published": true
}
```

## 🧪 Python bilan test qilish

### requests kutubxonasi bilan

```python
import requests

# Token olish
response = requests.post('http://127.0.0.1:8000/api/token/', 
    json={'username': 'admin', 'password': 'admin123'})
token = response.json()['token']

# Postlarni ko'rish
headers = {'Authorization': f'Token {token}'}
response = requests.get('http://127.0.0.1:8000/api/posts/', headers=headers)
posts = response.json()
print(posts)

# Post yaratish
new_post = {
    'title': 'Python dan yaratilgan post',
    'content': 'Bu post Python orqali yaratildi!',
    'published': True
}
response = requests.post('http://127.0.0.1:8000/api/posts/', 
    json=new_post, headers=headers)
print(response.json())
```

## ❌ Xatolar va ularni hal qilish

### 401 Unauthorized
**Sabab:** Token berilmagan yoki noto'g'ri
**Yechim:** Token olish va to'g'ri yuborish

### 403 Forbidden
**Sabab:** Ruxsat yo'q (masalan, boshqa odamning postini tahrirlash)
**Yechim:** Faqat o'z postlaringizni tahrirlang

### 404 Not Found
**Sabab:** Resurs topilmadi
**Yechim:** URL va ID ni tekshiring

### 400 Bad Request
**Sabab:** Noto'g'ri ma'lumot yuborilgan
**Yechim:** JSON formatini va maydonlarni tekshiring

## 📊 Test natijalari

Muvaffaqiyatli test uchun quyidagilarni tekshiring:

✅ Token olish ishlaydi
✅ Postlarni ko'rish ishlaydi
✅ Post yaratish ishlaydi (token bilan)
✅ Post yangilash ishlaydi (faqat muallif)
✅ Post o'chirish ishlaydi (faqat muallif)
✅ Izoh qoldirish ishlaydi
✅ Qidiruv va filtrlash ishlaydi
✅ Pagination ishlaydi

## 🎯 Keyingi qadamlar

1. Frontend yarating (React, Vue.js)
2. Unit testlar yozing
3. API documentation qo'shing (Swagger)
4. Production ga deploy qiling

Omad! 🚀

