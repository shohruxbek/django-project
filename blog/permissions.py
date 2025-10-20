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

