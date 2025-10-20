# Django REST Framework - To'liq Bosqichma-bosqich Darslik

Bu darslik Django REST Framework (DRF) ni **noldan** o'rganish uchun mo'ljallangan. Har bir qadam batafsil tushuntirilgan va **Mac** hamda **Windows** uchun alohida ko'rsatmalar berilgan.

> ⚠️ **MUHIM:** Har bir qadamni ketma-ket bajaring. Birorta qadamni o'tkazib yubormang!

## 📚 Mundarija

1. [Django REST Framework nima?](#1-django-rest-framework-nima)
2. [Muhitni tayyorlash](#2-muhitni-tayyorlash)
3. [Loyiha yaratish](#3-loyiha-yaratish)
4. [Django sozlamalari](#4-django-sozlamalari)
5. [Models - Ma'lumotlar modellari](#5-models---malumotlar-modellari)
6. [Admin panel sozlash](#6-admin-panel-sozlash)
7. [Serializers yaratish](#7-serializers-yaratish)
8. [Permissions yaratish](#8-permissions-yaratish)
9. [Views va ViewSets yaratish](#9-views-va-viewsets-yaratish)
10. [URL Routing sozlash](#10-url-routing-sozlash)
11. [Migratsiyalar va test ma'lumotlar](#11-migratsiyalar-va-test-malumotlar)
12. [API ni test qilish](#12-api-ni-test-qilish)
13. [Xulosa va keyingi qadamlar](#13-xulosa-va-keyingi-qadamlar)

---

## 1. Django REST Framework nima?

### 1.1. RESTful API nima?

**REST** (Representational State Transfer) - bu web servislar yaratish uchun arxitektura stili. 

**API** (Application Programming Interface) - bu dasturlar o'rtasida ma'lumot almashish uchun interfeys.

**RESTful API** quyidagi HTTP metodlaridan foydalanadi:

| Metod | Vazifa | Misol |
|-------|--------|-------|
| **GET** | Ma'lumotlarni o'qish | Barcha postlarni olish |
| **POST** | Yangi ma'lumot yaratish | Yangi post yaratish |
| **PUT** | Ma'lumotni to'liq yangilash | Postni to'liq yangilash |
| **PATCH** | Ma'lumotni qisman yangilash | Faqat sarlavhani yangilash |
| **DELETE** | Ma'lumotni o'chirish | Postni o'chirish |

### 1.2. Django REST Framework (DRF) nima?

DRF - bu Django asosida RESTful API yaratish uchun kuchli va moslashuvchan toolkit.

**DRF ning afzalliklari:**

- ✅ **Web-browsable API** - brauzerda API ni ko'rish va test qilish mumkin
- ✅ **Authentication** - turli autentifikatsiya usullari (Token, JWT, OAuth)
- ✅ **Permissions** - ruxsatlar tizimi
- ✅ **Serialization** - Python obyektlarini JSON formatga o'tkazish
- ✅ **ViewSets** - CRUD operatsiyalarini avtomatik yaratish
- ✅ **Routers** - URL larni avtomatik yaratish
- ✅ **Filtering, Searching, Pagination** - qidiruv va sahifalash

### 1.3. Biz nima yaratamiz?

Biz **Blog API** yaratamiz. Bu API da:

- 📝 **Posts** (Maqolalar) - CRUD operatsiyalari
- 💬 **Comments** (Izohlar) - Postlarga izoh qoldirish
- 🔐 **Authentication** - Token autentifikatsiya
- 🔒 **Permissions** - Faqat muallif o'z postini tahrirlashi mumkin
- 🔍 **Filtering & Searching** - Qidiruv va filtrlash
- 📄 **Pagination** - Sahifalash
- ⚡ **Custom Actions** - Postni nashr qilish/nashrdan olib tashlash

---

## 2. Muhitni tayyorlash

### 2.1. Python o'rnatilganligini tekshirish

**Mac:**
```bash
python3 --version
```

**Windows:**
```cmd
python --version
```

Natija: `Python 3.8` yoki undan yuqori versiya bo'lishi kerak.

> Agar Python o'rnatilmagan bo'lsa, [python.org](https://www.python.org/downloads/) dan yuklab oling.

### 2.2. Loyiha papkasini yaratish

**Mac:**
```bash
mkdir ~/Desktop/blog_api_project
cd ~/Desktop/blog_api_project
```

**Windows:**
```cmd
mkdir %USERPROFILE%\Desktop\blog_api_project
cd %USERPROFILE%\Desktop\blog_api_project
```

### 2.3. Virtual muhit yaratish

Virtual muhit - bu loyiha uchun alohida Python muhiti. Bu boshqa loyihalar bilan konflikt bo'lmasligini ta'minlaydi.

**Mac:**
```bash
python3 -m venv venv
```

**Windows:**
```cmd
python -m venv venv
```

Bu buyruq `venv` papkasini yaratadi.

### 2.4. Virtual muhitni faollashtirish

**Mac:**
```bash
source venv/bin/activate
```

Muvaffaqiyatli faollashtirilsa, terminal boshida `(venv)` ko'rinadi:
```
(venv) username@computer:~/Desktop/blog_api_project$
```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

> Agar PowerShell da xatolik bo'lsa:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> venv\Scripts\Activate.ps1
> ```

Muvaffaqiyatli faollashtirilsa:
```
(venv) C:\Users\YourUsername\Desktop\blog_api_project>
```

### 2.5. Kerakli paketlarni o'rnatish

**Mac va Windows (bir xil):**
```bash
pip install django djangorestframework django-filter
```

Bu buyruq quyidagilarni o'rnatadi:
- `django` - Django framework (5.2.7)
- `djangorestframework` - DRF (3.16.1)
- `django-filter` - Filtrlash uchun (25.2)

O'rnatilganligini tekshirish:
```bash
pip list
```

Natijada ko'rishingiz kerak:
```
Django                 5.2.7
djangorestframework    3.16.1
django-filter          25.2
```

---

## 3. Loyiha yaratish

### 3.1. Django loyihasini yaratish

**Mac va Windows (bir xil):**
```bash
django-admin startproject blog_api .
```

> **Muhim:** Oxiridagi nuqta (`.`) - bu loyihani joriy papkada yaratish uchun.

Bu buyruq quyidagi strukturani yaratadi:
```
blog_api_project/
├── blog_api/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py      # Asosiy sozlamalar
│   ├── urls.py          # Asosiy URL routing
│   └── wsgi.py
├── manage.py            # Django boshqaruv skripti
└── venv/
```

### 3.2. Django aplikatsiyasini yaratish

**Mac va Windows (bir xil):**
```bash
python manage.py startapp blog
```

Bu buyruq `blog` aplikatsiyasini yaratadi:
```
blog/
├── __init__.py
├── admin.py             # Admin panel sozlamalari
├── apps.py
├── migrations/          # Ma'lumotlar bazasi migratsiyalari
│   └── __init__.py
├── models.py            # Ma'lumotlar modellari
├── tests.py             # Testlar
└── views.py             # Views (API mantiq)
```

### 3.3. Loyiha strukturasini tekshirish

**Mac:**
```bash
ls -la
```

**Windows:**
```cmd
dir
```

Natija:
```
blog_api_project/
├── blog/                # Blog aplikatsiyasi
├── blog_api/            # Asosiy loyiha sozlamalari
├── manage.py
└── venv/
```

---

## 4. Django sozlamalari

### 4.1. settings.py faylini ochish

Matn muharririda `blog_api/settings.py` faylini oching.

**Mac:**
```bash
# Nano bilan
nano blog_api/settings.py

# yoki VS Code bilan
code blog_api/settings.py
```

**Windows:**
```cmd
# Notepad bilan
notepad blog_api\settings.py

# yoki VS Code bilan
code blog_api\settings.py
```

### 4.2. INSTALLED_APPS ni yangilash

`blog_api/settings.py` faylida `INSTALLED_APPS` ni toping (33-40 qatorlar atrofida).

**OLDINGI KOD (33-40 qatorlar):**
```python
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]
```

**YANGI KOD (buni yozing):**
```python
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Third party apps
    "rest_framework",
    "rest_framework.authtoken",
    "django_filters",
    # Local apps
    "blog",
]
```

**Tushuntirish:**
- `rest_framework` - DRF asosiy paketi
- `rest_framework.authtoken` - Token autentifikatsiya
- `django_filters` - Filtrlash uchun
- `blog` - Bizning aplikatsiyamiz

### 4.3. REST Framework sozlamalarini qo'shish

`blog_api/settings.py` faylining **oxiriga** (122-qatordan keyin) quyidagi kodni qo'shing:

```python
# Django REST Framework sozlamalari
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
}
```

**Tushuntirish:**
- `TokenAuthentication` - Token orqali autentifikatsiya
- `SessionAuthentication` - Session orqali autentifikatsiya (brauzer uchun)
- `IsAuthenticatedOrReadOnly` - O'qish uchun hamma, yozish uchun faqat tizimga kirganlar
- `PAGE_SIZE: 10` - Har bir sahifada 10 ta element

### 4.4. Faylni saqlash

**Mac (nano):**
- `Ctrl + O` - saqlash
- `Enter` - tasdiqlash
- `Ctrl + X` - chiqish

**Windows (notepad):**
- `File` → `Save`

**VS Code:**
- `Ctrl + S` (Windows) yoki `Cmd + S` (Mac)

---

## 5. Models - Ma'lumotlar modellari

Models - bu ma'lumotlar bazasidagi jadvallarni ifodalaydi. Har bir model - bu Python class, har bir class - bu jadval.

### 5.1. blog/models.py faylini ochish

**Mac va Windows:**
```bash
code blog/models.py
# yoki
nano blog/models.py    # Mac
notepad blog\models.py # Windows
```

### 5.2. Post va Comment modellarini yaratish

`blog/models.py` faylini **to'liq o'chirib**, quyidagi kodni yozing:

```python
from django.db import models
from django.contrib.auth.models import User


class Post(models.Model):
    """
    Blog post modeli
    """
    title = models.CharField(max_length=200, verbose_name="Sarlavha")
    content = models.TextField(verbose_name="Mazmun")
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='posts',
        verbose_name="Muallif"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="O'zgartirilgan vaqt")
    published = models.BooleanField(default=False, verbose_name="Nashr qilingan")

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Post"
        verbose_name_plural = "Postlar"

    def __str__(self):
        return self.title


class Comment(models.Model):
    """
    Izoh modeli
    """
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name="Post"
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name="Muallif"
    )
    text = models.TextField(verbose_name="Izoh matni")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Izoh"
        verbose_name_plural = "Izohlar"

    def __str__(self):
        return f"{self.author.username} - {self.post.title[:30]}"
```

### 5.3. Kod tushuntirmasi

**Post modeli maydonlari:**

| Maydon | Turi | Tushuntirish |
|--------|------|--------------|
| `title` | CharField | Sarlavha (max 200 belgi) |
| `content` | TextField | Post mazmuni (cheksiz) |
| `author` | ForeignKey | Muallif (User modeliga bog'lanish) |
| `created_at` | DateTimeField | Yaratilgan vaqt (avtomatik) |
| `updated_at` | DateTimeField | O'zgartirilgan vaqt (avtomatik) |
| `published` | BooleanField | Nashr qilinganmi? (True/False) |

**Muhim tushunchalar:**

- **ForeignKey** - boshqa modelga bog'lanish (masalan, Post → User)
- **on_delete=CASCADE** - agar User o'chirilsa, uning barcha postlari ham o'chiriladi
- **related_name='posts'** - User dan postlarga murojaat qilish: `user.posts.all()`
- **auto_now_add=True** - yaratilganda avtomatik vaqt qo'yiladi
- **auto_now=True** - har safar yangilanganda vaqt yangilanadi
- **verbose_name** - Admin panelda ko'rinadigan nom

**Meta class:**
- `ordering = ['-created_at']` - eng yangi postlar birinchi bo'ladi (minus belgisi - teskari tartib)
- `verbose_name` - Admin panelda ko'rinadigan nom

**__str__ metodi:**
- Bu model obyektini matn sifatida ko'rsatadi (masalan, admin panelda)

### 5.4. Faylni saqlash

Faylni saqlang (`Ctrl+S` yoki `Cmd+S`).

---

## 6. Admin panel sozlash

Admin panel - bu Django ning tayyor boshqaruv paneli. Bu yerda ma'lumotlarni qo'lda boshqarish mumkin.

### 6.1. blog/admin.py faylini ochish

```bash
code blog/admin.py
```

### 6.2. Admin konfiguratsiyasini yozish

`blog/admin.py` faylini **to'liq o'chirib**, quyidagi kodni yozing:

```python
from django.contrib import admin
from .models import Post, Comment


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'published', 'created_at']
    list_filter = ['published', 'created_at']
    search_fields = ['title', 'content']
    date_hierarchy = 'created_at'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['author', 'post', 'created_at']
    list_filter = ['created_at']
    search_fields = ['text']
```

**Tushuntirish:**

- `@admin.register(Post)` - Post modelini admin panelga qo'shish
- `list_display` - jadvalda ko'rinadigan ustunlar
- `list_filter` - o'ng tarafda filtrlash paneli
- `search_fields` - qidiruv maydonlari
- `date_hierarchy` - yuqorida sana bo'yicha navigatsiya

### 6.3. Faylni saqlash

Faylni saqlang.

---

## 7. Serializers yaratish

Serializers - bu Python obyektlarini JSON formatga (va aksincha) o'tkazadi. API da ma'lumotlar JSON formatida uzatiladi.

### 7.1. blog/serializers.py faylini yaratish

Bu fayl mavjud emas, biz uni yaratamiz.

**Mac va Windows:**
```bash
code blog/serializers.py
# yoki
touch blog/serializers.py && code blog/serializers.py    # Mac
type nul > blog\serializers.py && code blog\serializers.py # Windows
```

### 7.2. Serializers kodini yozish

`blog/serializers.py` fayliga quyidagi kodni yozing:

```python
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Post, Comment


class UserSerializer(serializers.ModelSerializer):
    """
    User serializer - foydalanuvchi ma'lumotlarini ko'rsatish uchun
    """
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']


class CommentSerializer(serializers.ModelSerializer):
    """
    Comment serializer - izohlarni ko'rsatish va yaratish uchun
    """
    author = UserSerializer(read_only=True)
    author_id = serializers.IntegerField(write_only=True, required=False)

    class Meta:
        model = Comment
        fields = ['id', 'post', 'author', 'author_id', 'text', 'created_at']
        read_only_fields = ['id', 'created_at']

    def create(self, validated_data):
        # Agar author_id berilmagan bo'lsa, request.user dan olamiz
        if 'author_id' not in validated_data:
            validated_data['author'] = self.context['request'].user
        else:
            author_id = validated_data.pop('author_id')
            validated_data['author_id'] = author_id
        return super().create(validated_data)


class PostSerializer(serializers.ModelSerializer):
    """
    Post serializer - postlarni ko'rsatish va yaratish uchun
    """
    author = UserSerializer(read_only=True)
    author_id = serializers.IntegerField(write_only=True, required=False)
    comments = CommentSerializer(many=True, read_only=True)
    comments_count = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = [
            'id', 'title', 'content', 'author', 'author_id',
            'created_at', 'updated_at', 'published',
            'comments', 'comments_count'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_comments_count(self, obj):
        """Izohlar sonini qaytaradi"""
        return obj.comments.count()

    def create(self, validated_data):
        # Agar author_id berilmagan bo'lsa, request.user dan olamiz
        if 'author_id' not in validated_data:
            validated_data['author'] = self.context['request'].user
        else:
            author_id = validated_data.pop('author_id')
            validated_data['author_id'] = author_id
        return super().create(validated_data)


class PostListSerializer(serializers.ModelSerializer):
    """
    Post list serializer - postlar ro'yxatini ko'rsatish uchun (yengil versiya)
    """
    author = UserSerializer(read_only=True)
    comments_count = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = [
            'id', 'title', 'author', 'created_at',
            'updated_at', 'published', 'comments_count'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_comments_count(self, obj):
        """Izohlar sonini qaytaradi"""
        return obj.comments.count()
```

### 7.3. Kod tushuntirmasi

**ModelSerializer:**
- `ModelSerializer` - model asosida avtomatik serializer yaratadi
- `fields` - qaysi maydonlarni JSON da ko'rsatish
- `read_only_fields` - faqat o'qish uchun (yaratish/yangilashda berilmaydi)

**Nested Serializers:**
- `author = UserSerializer(read_only=True)` - Post ichida User ma'lumotlarini ko'rsatish
- `comments = CommentSerializer(many=True, read_only=True)` - Post ichida barcha izohlarni ko'rsatish

**SerializerMethodField:**
- `comments_count = serializers.SerializerMethodField()` - maxsus maydon
- `get_comments_count(self, obj)` - bu maydonning qiymatini hisoblash

**write_only va read_only:**
- `read_only=True` - faqat o'qish uchun (JSON da ko'rinadi, lekin yaratishda berilmaydi)
- `write_only=True` - faqat yozish uchun (yaratishda beriladi, lekin JSON da ko'rinmaydi)

### 7.4. Faylni saqlash

Faylni saqlang.

---

## 8. Permissions yaratish

Permissions - bu kim nimani qila olishini belgilaydi. Masalan, faqat muallif o'z postini tahrirlashi mumkin.

### 8.1. blog/permissions.py faylini yaratish

**Mac va Windows:**
```bash
code blog/permissions.py
```

### 8.2. Permission kodini yozish

`blog/permissions.py` fayliga quyidagi kodni yozing:

```python
from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Faqat muallif o'z postini yoki izohini tahrirlashi/o'chirishi mumkin.
    Boshqalar faqat o'qiy oladi.
    """

    def has_object_permission(self, request, view, obj):
        # O'qish uchun ruxsat (GET, HEAD, OPTIONS)
        if request.method in permissions.SAFE_METHODS:
            return True

        # Yozish uchun faqat muallif
        return obj.author == request.user
```

### 8.3. Kod tushuntirmasi

**BasePermission:**
- `BasePermission` - barcha permissionlar uchun asosiy class

**has_object_permission:**
- Bu metod har bir obyekt uchun tekshiriladi
- `request.method in permissions.SAFE_METHODS` - GET, HEAD, OPTIONS (o'qish)
- `obj.author == request.user` - obyekt muallifi = joriy foydalanuvchi

**SAFE_METHODS:**
- GET, HEAD, OPTIONS - bu metodlar ma'lumotlarni o'zgartirmaydi

### 8.4. Faylni saqlash

Faylni saqlang.

---

## 9. Views va ViewSets yaratish

Views - bu API mantiqini boshqaradi. ViewSet - bu bir nechta view larni birlashtiradigan class.

### 9.1. blog/views.py faylini ochish

```bash
code blog/views.py
```

### 9.2. Views kodini yozish

`blog/views.py` faylini **to'liq o'chirib**, quyidagi kodni yozing:

```python
from rest_framework import viewsets, permissions, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Post, Comment
from .serializers import (
    PostSerializer,
    PostListSerializer,
    CommentSerializer,
    UserSerializer
)
from .permissions import IsAuthorOrReadOnly


class PostViewSet(viewsets.ModelViewSet):
    """
    Post ViewSet - CRUD operatsiyalari uchun

    list: Barcha postlarni ko'rish
    create: Yangi post yaratish
    retrieve: Bitta postni ko'rish
    update: Postni yangilash
    partial_update: Postni qisman yangilash
    destroy: Postni o'chirish
    """
    queryset = Post.objects.all()
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['published', 'author']
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'updated_at']

    def get_serializer_class(self):
        """
        List uchun yengil serializer, boshqalar uchun to'liq serializer
        """
        if self.action == 'list':
            return PostListSerializer
        return PostSerializer

    def perform_create(self, serializer):
        """
        Post yaratishda avtomatik author qo'shish
        """
        serializer.save(author=self.request.user)

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def publish(self, request, pk=None):
        """
        Postni nashr qilish
        """
        post = self.get_object()
        if post.author != request.user:
            return Response(
                {'detail': 'Faqat muallif postni nashr qilishi mumkin.'},
                status=status.HTTP_403_FORBIDDEN
            )
        post.published = True
        post.save()
        serializer = self.get_serializer(post)
        return Response(serializer.data)

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def unpublish(self, request, pk=None):
        """
        Postni nashrdan olib tashlash
        """
        post = self.get_object()
        if post.author != request.user:
            return Response(
                {'detail': 'Faqat muallif postni nashrdan olib tashlashi mumkin.'},
                status=status.HTTP_403_FORBIDDEN
            )
        post.published = False
        post.save()
        serializer = self.get_serializer(post)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def comments(self, request, pk=None):
        """
        Postga tegishli barcha izohlarni ko'rish
        """
        post = self.get_object()
        comments = post.comments.all()
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data)


class CommentViewSet(viewsets.ModelViewSet):
    """
    Comment ViewSet - CRUD operatsiyalari uchun
    """
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['post', 'author']
    ordering_fields = ['created_at']

    def perform_create(self, serializer):
        """
        Izoh yaratishda avtomatik author qo'shish
        """
        serializer.save(author=self.request.user)
```

### 9.3. Kod tushuntirmasi

**ModelViewSet:**
- `ModelViewSet` - CRUD operatsiyalarini avtomatik yaratadi:
  - `list()` - GET /api/posts/ - barcha postlar
  - `create()` - POST /api/posts/ - yangi post
  - `retrieve()` - GET /api/posts/1/ - bitta post
  - `update()` - PUT /api/posts/1/ - to'liq yangilash
  - `partial_update()` - PATCH /api/posts/1/ - qisman yangilash
  - `destroy()` - DELETE /api/posts/1/ - o'chirish

**queryset:**
- `queryset = Post.objects.all()` - barcha postlarni olish

**permission_classes:**
- `IsAuthenticatedOrReadOnly` - o'qish uchun hamma, yozish uchun faqat tizimga kirganlar
- `IsAuthorOrReadOnly` - tahrirlash uchun faqat muallif

**filter_backends:**
- `DjangoFilterBackend` - filtrlash
- `SearchFilter` - qidiruv
- `OrderingFilter` - tartiblash

**Custom Actions:**
- `@action(detail=True, methods=['post'])` - maxsus action
- `detail=True` - bitta obyekt uchun (masalan, /api/posts/1/publish/)
- `detail=False` - barcha obyektlar uchun (masalan, /api/posts/published/)

**perform_create:**
- Bu metod obyekt yaratilishidan oldin chaqiriladi
- `serializer.save(author=self.request.user)` - avtomatik author qo'shish

### 9.4. Faylni saqlash

Faylni saqlang.

---

## 10. URL Routing sozlash

URL Routing - bu API endpoints larni sozlash.

### 10.1. blog/urls.py faylini yaratish

**Mac va Windows:**
```bash
code blog/urls.py
```

### 10.2. blog/urls.py kodini yozish

`blog/urls.py` fayliga quyidagi kodni yozing:

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, CommentViewSet

# Router yaratish
router = DefaultRouter()
router.register(r'posts', PostViewSet, basename='post')
router.register(r'comments', CommentViewSet, basename='comment')

urlpatterns = [
    path('', include(router.urls)),
]
```

**Tushuntirish:**

- `DefaultRouter()` - avtomatik URL larni yaratadi
- `router.register(r'posts', PostViewSet)` - PostViewSet uchun URL lar:
  - GET /posts/ - barcha postlar
  - POST /posts/ - yangi post
  - GET /posts/1/ - bitta post
  - PUT /posts/1/ - yangilash
  - PATCH /posts/1/ - qisman yangilash
  - DELETE /posts/1/ - o'chirish
  - POST /posts/1/publish/ - custom action
  - POST /posts/1/unpublish/ - custom action
  - GET /posts/1/comments/ - custom action

### 10.3. blog_api/urls.py ni yangilash

**Mac va Windows:**
```bash
code blog_api/urls.py
```

`blog_api/urls.py` faylini ochib, quyidagicha o'zgartiring:

**OLDINGI KOD (18-23 qatorlar):**
```python
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("admin/", admin.site.urls),
]
```

**YANGI KOD:**
```python
from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include('blog.urls')),
    path("api/auth/", include('rest_framework.urls')),
    path("api/token/", obtain_auth_token, name='api_token_auth'),
]
```

**Tushuntirish:**

- `path("api/", include('blog.urls'))` - blog URL larini /api/ ostiga qo'shish
- `path("api/auth/", include('rest_framework.urls'))` - DRF ning login/logout sahifalari
- `path("api/token/", obtain_auth_token)` - token olish uchun endpoint

**Yakuniy URL lar:**
- http://127.0.0.1:8000/admin/ - Admin panel
- http://127.0.0.1:8000/api/posts/ - Postlar
- http://127.0.0.1:8000/api/comments/ - Izohlar
- http://127.0.0.1:8000/api/token/ - Token olish
- http://127.0.0.1:8000/api/auth/login/ - Login sahifasi

### 10.4. Faylni saqlash

Faylni saqlang.

---

## 11. Migratsiyalar va test ma'lumotlar

### 11.1. Migratsiyalarni yaratish

Migratsiyalar - bu ma'lumotlar bazasi strukturasini yaratish/o'zgartirish uchun fayllar.

**Mac va Windows (bir xil):**
```bash
python manage.py makemigrations
```

Natija:
```
Migrations for 'blog':
  blog/migrations/0001_initial.py
    + Create model Post
    + Create model Comment
```

### 11.2. Migratsiyalarni bajarish

```bash
python manage.py migrate
```

Natija:
```
Operations to perform:
  Apply all migrations: admin, auth, authtoken, blog, contenttypes, sessions
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying admin.0001_initial... OK
  ...
  Applying blog.0001_initial... OK
  ...
```

Bu buyruq ma'lumotlar bazasini yaratadi (`db.sqlite3` fayli).

### 11.3. requirements.txt yaratish

```bash
pip freeze > requirements.txt
```

Bu fayl barcha o'rnatilgan paketlarni saqlaydi.

### 11.4. Test ma'lumotlarini yaratish

Test uchun skript yaratamiz.

**Mac va Windows:**
```bash
code test_api.py
```

`test_api.py` fayliga quyidagi kodni yozing:

```python
"""
API ni test qilish uchun oddiy skript
"""
import os
import django

# Django sozlamalarini yuklash
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_api.settings')
django.setup()

from django.contrib.auth.models import User
from blog.models import Post, Comment
from rest_framework.authtoken.models import Token

def create_test_data():
    """Test ma'lumotlarini yaratish"""

    print("\n" + "="*50)
    print("🚀 TEST MA'LUMOTLARINI YARATISH")
    print("="*50 + "\n")

    # Foydalanuvchilarni yaratish
    print("1. Foydalanuvchilar yaratilmoqda...")

    # Admin foydalanuvchi
    admin, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@example.com',
            'is_staff': True,
            'is_superuser': True
        }
    )
    if created:
        admin.set_password('admin123')
        admin.save()
        print(f"   ✅ Admin yaratildi: username=admin, password=admin123")
    else:
        print(f"   ℹ️  Admin allaqachon mavjud")

    # Oddiy foydalanuvchi
    user1, created = User.objects.get_or_create(
        username='john',
        defaults={
            'email': 'john@example.com',
            'first_name': 'John',
            'last_name': 'Doe'
        }
    )
    if created:
        user1.set_password('john123')
        user1.save()
        print(f"   ✅ Foydalanuvchi yaratildi: username=john, password=john123")
    else:
        print(f"   ℹ️  john allaqachon mavjud")

    # Tokenlarni yaratish
    print("\n2. Tokenlar yaratilmoqda...")
    admin_token, created = Token.objects.get_or_create(user=admin)
    print(f"   Admin token: {admin_token.key}")

    user1_token, created = Token.objects.get_or_create(user=user1)
    print(f"   John token: {user1_token.key}")

    # Postlar yaratish
    print("\n3. Postlar yaratilmoqda...")

    post1, created = Post.objects.get_or_create(
        title="Django REST Framework ga kirish",
        defaults={
            'content': "DRF - bu Django asosida RESTful API yaratish uchun kuchli framework. U juda ko'p imkoniyatlar beradi.",
            'author': admin,
            'published': True
        }
    )
    if created:
        print(f"   ✅ Post yaratildi: {post1.title}")

    post2, created = Post.objects.get_or_create(
        title="Python dasturlash tili",
        defaults={
            'content': "Python - bu oddiy va kuchli dasturlash tili. U web development, data science va boshqa ko'p sohalarda ishlatiladi.",
            'author': user1,
            'published': True
        }
    )
    if created:
        print(f"   ✅ Post yaratildi: {post2.title}")

    post3, created = Post.objects.get_or_create(
        title="API yaratish bo'yicha qo'llanma",
        defaults={
            'content': "Bu post hali nashr qilinmagan. Faqat muallif ko'ra oladi.",
            'author': admin,
            'published': False
        }
    )
    if created:
        print(f"   ✅ Post yaratildi (nashr qilinmagan): {post3.title}")

    # Izohlar yaratish
    print("\n4. Izohlar yaratilmoqda...")

    comment1, created = Comment.objects.get_or_create(
        post=post1,
        author=user1,
        defaults={
            'text': "Juda foydali post! Rahmat!"
        }
    )
    if created:
        print(f"   ✅ Izoh yaratildi: {comment1.text[:30]}...")

    comment2, created = Comment.objects.get_or_create(
        post=post1,
        author=admin,
        defaults={
            'text': "Xush kelibsiz! Davom ettiramiz."
        }
    )
    if created:
        print(f"   ✅ Izoh yaratildi: {comment2.text[:30]}...")

    comment3, created = Comment.objects.get_or_create(
        post=post2,
        author=admin,
        defaults={
            'text': "Python haqiqatan ham ajoyib til!"
        }
    )
    if created:
        print(f"   ✅ Izoh yaratildi: {comment3.text[:30]}...")

    # Statistika
    print("\n" + "="*50)
    print("📊 STATISTIKA:")
    print("="*50)
    print(f"Foydalanuvchilar: {User.objects.count()}")
    print(f"Postlar: {Post.objects.count()}")
    print(f"Nashr qilingan postlar: {Post.objects.filter(published=True).count()}")
    print(f"Izohlar: {Comment.objects.count()}")
    print("="*50)

    # API test qilish uchun ma'lumotlar
    print("\n" + "="*50)
    print("🔑 API TEST UCHUN MA'LUMOTLAR:")
    print("="*50)
    print(f"Admin: username=admin, password=admin123")
    print(f"Admin Token: {admin_token.key}")
    print(f"\nUser: username=john, password=john123")
    print(f"User Token: {user1_token.key}")
    print("\n📝 API Endpoints:")
    print("  - http://127.0.0.1:8000/api/posts/")
    print("  - http://127.0.0.1:8000/api/comments/")
    print("  - http://127.0.0.1:8000/api/token/")
    print("  - http://127.0.0.1:8000/admin/")
    print("="*50)
    print("\n✅ Tayyor! Endi serverni ishga tushiring:")
    print("   python manage.py runserver\n")

if __name__ == '__main__':
    create_test_data()
```

### 11.5. Test skriptini ishga tushirish

```bash
python test_api.py
```

Natija:
```
==================================================
🚀 TEST MA'LUMOTLARINI YARATISH
==================================================

1. Foydalanuvchilar yaratilmoqda...
   ✅ Admin yaratildi: username=admin, password=admin123
   ✅ Foydalanuvchi yaratildi: username=john, password=john123

2. Tokenlar yaratilmoqda...
   Admin token: bd13793c76941868e2d07369a1a6f04bea44ab8c
   John token: 2b2fb0988feded363a2613a8736f3ac8efaf1ed5

3. Postlar yaratilmoqda...
   ✅ Post yaratildi: Django REST Framework ga kirish
   ✅ Post yaratildi: Python dasturlash tili
   ✅ Post yaratildi (nashr qilinmagan): API yaratish bo'yicha qo'llanma

4. Izohlar yaratilmoqda...
   ✅ Izoh yaratildi: Juda foydali post! Rahmat!...
   ✅ Izoh yaratildi: Xush kelibsiz! Davom ettiramiz...
   ✅ Izoh yaratildi: Python haqiqatan ham ajoyib ti...

==================================================
📊 STATISTIKA:
==================================================
Foydalanuvchilar: 2
Postlar: 3
Nashr qilingan postlar: 2
Izohlar: 3
==================================================

🔑 API TEST UCHUN MA'LUMOTLAR:
==================================================
Admin: username=admin, password=admin123
Admin Token: bd13793c76941868e2d07369a1a6f04bea44ab8c

User: username=john, password=john123
User Token: 2b2fb0988feded363a2613a8736f3ac8efaf1ed5

📝 API Endpoints:
  - http://127.0.0.1:8000/api/posts/
  - http://127.0.0.1:8000/api/comments/
  - http://127.0.0.1:8000/api/token/
  - http://127.0.0.1:8000/admin/
==================================================

✅ Tayyor! Endi serverni ishga tushiring:
   python manage.py runserver
```

---

## 12. API ni test qilish

### 12.1. Serverni ishga tushirish

**Mac va Windows (bir xil):**
```bash
python manage.py runserver
```

Natija:
```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
October 20, 2025 - 08:21:01
Django version 5.2.7, using settings 'blog_api.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

Server ishga tushdi! ✅

### 12.2. Brauzerda test qilish

Brauzeringizni oching va quyidagi manzilga kiring:

```
http://127.0.0.1:8000/api/posts/
```

Siz DRF ning ajoyib web interface ini ko'rasiz! 🎉

**Ko'rinadigan narsalar:**
- Barcha postlar ro'yxati
- Har bir postning ma'lumotlari (title, author, comments_count, va h.k.)
- Pagination (sahifalash)
- Filtrlash va qidiruv paneli

### 12.3. Admin panelga kirish

```
http://127.0.0.1:8000/admin/
```

Login qiling:
- Username: `admin`
- Password: `admin123`

Admin panelda siz postlar va izohlarni qo'lda boshqarishingiz mumkin.

### 12.4. curl bilan test qilish

Yangi terminal oching (server ishlab turgan terminaldan boshqa).

**1. Barcha postlarni ko'rish:**

**Mac va Windows (bir xil):**
```bash
curl http://127.0.0.1:8000/api/posts/
```

**2. Token olish:**

```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"admin\", \"password\": \"admin123\"}"
```

**Windows (CMD) uchun:**
```cmd
curl -X POST http://127.0.0.1:8000/api/token/ -H "Content-Type: application/json" -d "{\"username\": \"admin\", \"password\": \"admin123\"}"
```

Natija:
```json
{
  "token": "bd13793c76941868e2d07369a1a6f04bea44ab8c"
}
```

**3. Yangi post yaratish (token bilan):**

**Mac:**
```bash
curl -X POST http://127.0.0.1:8000/api/posts/ \
  -H "Authorization: Token bd13793c76941868e2d07369a1a6f04bea44ab8c" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Mening yangi postim",
    "content": "Bu juda qiziqarli post!",
    "published": true
  }'
```

**Windows (CMD):**
```cmd
curl -X POST http://127.0.0.1:8000/api/posts/ -H "Authorization: Token bd13793c76941868e2d07369a1a6f04bea44ab8c" -H "Content-Type: application/json" -d "{\"title\": \"Mening yangi postim\", \"content\": \"Bu juda qiziqarli post!\", \"published\": true}"
```

**4. Postni qidirish:**

```bash
curl "http://127.0.0.1:8000/api/posts/?search=django"
```

**5. Postlarni filtrlash:**

```bash
curl "http://127.0.0.1:8000/api/posts/?published=true"
```

**6. Izoh qoldirish:**

**Mac:**
```bash
curl -X POST http://127.0.0.1:8000/api/comments/ \
  -H "Authorization: Token 2b2fb0988feded363a2613a8736f3ac8efaf1ed5" \
  -H "Content-Type: application/json" \
  -d '{
    "post": 1,
    "text": "Ajoyib post!"
  }'
```

### 12.5. Postman bilan test qilish

1. [Postman](https://www.postman.com/downloads/) ni yuklab oling
2. Yangi request yarating
3. URL: `http://127.0.0.1:8000/api/posts/`
4. Method: GET
5. Send tugmasini bosing

**Token bilan so'rov:**
1. Headers tabiga o'ting
2. Key: `Authorization`
3. Value: `Token bd13793c76941868e2d07369a1a6f04bea44ab8c`
4. Send tugmasini bosing

### 12.6. Barcha API endpoints

| Endpoint | Method | Tavsif | Auth kerakmi? |
|----------|--------|--------|---------------|
| `/api/posts/` | GET | Barcha postlar | Yo'q |
| `/api/posts/` | POST | Yangi post | Ha |
| `/api/posts/1/` | GET | Bitta post | Yo'q |
| `/api/posts/1/` | PUT | Postni yangilash | Ha (muallif) |
| `/api/posts/1/` | PATCH | Qisman yangilash | Ha (muallif) |
| `/api/posts/1/` | DELETE | Postni o'chirish | Ha (muallif) |
| `/api/posts/1/publish/` | POST | Nashr qilish | Ha (muallif) |
| `/api/posts/1/unpublish/` | POST | Nashrdan olib tashlash | Ha (muallif) |
| `/api/posts/1/comments/` | GET | Post izohlarini ko'rish | Yo'q |
| `/api/comments/` | GET | Barcha izohlar | Yo'q |
| `/api/comments/` | POST | Yangi izoh | Ha |
| `/api/comments/1/` | GET | Bitta izoh | Yo'q |
| `/api/comments/1/` | PUT | Izohni yangilash | Ha (muallif) |
| `/api/comments/1/` | DELETE | Izohni o'chirish | Ha (muallif) |
| `/api/token/` | POST | Token olish | Yo'q |
| `/admin/` | GET | Admin panel | Ha (admin) |

---

## 13. Xulosa va keyingi qadamlar

### 13.1. Nima o'rgandik?

Tabriklaymiz! 🎉 Siz Django REST Framework ning asoslarini o'rgandingiz:

✅ **Django loyihasini yaratish** - django-admin va manage.py
✅ **Models** - Ma'lumotlar bazasi strukturasi (Post, Comment)
✅ **Admin panel** - Ma'lumotlarni qo'lda boshqarish
✅ **Serializers** - Python obyektlarini JSON ga o'tkazish
✅ **Permissions** - Ruxsatlar tizimi (IsAuthorOrReadOnly)
✅ **ViewSets** - CRUD operatsiyalari (ModelViewSet)
✅ **Routers** - URL larni avtomatik yaratish
✅ **Authentication** - Token autentifikatsiya
✅ **Filtering & Searching** - Qidiruv va filtrlash
✅ **Custom Actions** - Maxsus funksiyalar (publish/unpublish)
✅ **Testing** - API ni test qilish (brauzer, curl, Postman)

### 13.2. Loyiha strukturasi

```
blog_api_project/
├── blog/                          # Blog aplikatsiyasi
│   ├── migrations/               # Ma'lumotlar bazasi migratsiyalari
│   │   └── 0001_initial.py
│   ├── __init__.py
│   ├── admin.py                  # Admin panel sozlamalari
│   ├── apps.py
│   ├── models.py                 # Post va Comment modellari
│   ├── permissions.py            # IsAuthorOrReadOnly
│   ├── serializers.py            # DRF serializers
│   ├── tests.py
│   ├── urls.py                   # Blog URL routing
│   └── views.py                  # PostViewSet, CommentViewSet
├── blog_api/                      # Asosiy loyiha sozlamalari
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py               # Django sozlamalari
│   ├── urls.py                   # Asosiy URL routing
│   └── wsgi.py
├── venv/                          # Virtual muhit
├── db.sqlite3                     # Ma'lumotlar bazasi
├── manage.py                      # Django boshqaruv skripti
├── requirements.txt               # Python paketlar ro'yxati
├── test_api.py                    # Test ma'lumotlarini yaratish skripti
├── README.md                      # Loyiha haqida ma'lumot
├── DARSLIK.md                     # Bu fayl
└── API_TESTING.md                 # API test qilish qo'llanmasi
```

### 13.3. Keyingi qadamlar

**1. Testlar yozish:**
```python
# blog/tests.py
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from .models import Post

class PostAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='test', password='test123')
        self.client.force_authenticate(user=self.user)

    def test_create_post(self):
        data = {'title': 'Test', 'content': 'Test content', 'published': True}
        response = self.client.post('/api/posts/', data)
        self.assertEqual(response.status_code, 201)
```

**2. Frontend yaratish:**
- React, Vue.js yoki Angular bilan
- API ga so'rovlar yuborish (fetch, axios)
- Token ni localStorage da saqlash

**3. Qo'shimcha funksiyalar:**
- Like/Dislike tizimi
- Rasm yuklash (ImageField)
- Kategoriyalar
- Teglar
- Qidiruv tarixini saqlash

**4. Xavfsizlik:**
- CORS sozlash (django-cors-headers)
- Rate limiting (throttling)
- HTTPS ishlatish
- Environment variables (.env fayl)

**5. Deployment:**
- Heroku
- DigitalOcean
- AWS
- Railway

**6. Documentation:**
- Swagger/OpenAPI (drf-yasg)
- Redoc

### 13.4. Foydali havolalar

- [Django hujjatlari](https://docs.djangoproject.com/)
- [DRF hujjatlari](https://www.django-rest-framework.org/)
- [DRF Tutorial](https://www.django-rest-framework.org/tutorial/quickstart/)
- [REST API best practices](https://restfulapi.net/)
- [HTTP Status Codes](https://httpstatuses.com/)

### 13.5. Yordam

Agar savollaringiz bo'lsa:
- `README.md` - loyiha haqida umumiy ma'lumot
- `API_TESTING.md` - API ni test qilish bo'yicha batafsil qo'llanma
- DRF rasmiy hujjatlariga murojaat qiling

---

## 🎓 Yakuniy tekshiruv ro'yxati

Quyidagi barcha qadamlarni bajarganingizni tekshiring:

- [ ] Python o'rnatilgan (3.8+)
- [ ] Virtual muhit yaratilgan va faollashtirilgan
- [ ] Django, DRF va django-filter o'rnatilgan
- [ ] Django loyihasi yaratilgan (blog_api)
- [ ] Blog aplikatsiyasi yaratilgan
- [ ] settings.py sozlangan (INSTALLED_APPS, REST_FRAMEWORK)
- [ ] Models yaratilgan (Post, Comment)
- [ ] Admin panel sozlangan
- [ ] Serializers yaratilgan (UserSerializer, PostSerializer, CommentSerializer, PostListSerializer)
- [ ] Permissions yaratilgan (IsAuthorOrReadOnly)
- [ ] Views yaratilgan (PostViewSet, CommentViewSet)
- [ ] URLs sozlangan (blog/urls.py, blog_api/urls.py)
- [ ] Migratsiyalar bajarilgan (makemigrations, migrate)
- [ ] Test ma'lumotlar yaratilgan (test_api.py)
- [ ] Server ishga tushirilgan (runserver)
- [ ] API brauzerda test qilingan
- [ ] curl bilan test qilingan
- [ ] Admin panelga kirilgan

Agar barcha qadamlar bajarilgan bo'lsa - **TABRIKLAYMIZ!** 🎉

Siz Django REST Framework ni muvaffaqiyatli o'rgandingiz va to'liq ishlaydigan Blog API yaratdingiz!

---

**Omad va yaxshi dasturlash!** 🚀

*Bu darslik [Your Name] tomonidan tayyorlangan.*

