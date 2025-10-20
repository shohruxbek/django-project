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

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 TEST MA'LUMOTLARINI YARATISH")
    print("="*50 + "\n")
    create_test_data()
    print("\n✅ Tayyor! Endi serverni ishga tushiring:")
    print("   python manage.py runserver")
    print("\n")

