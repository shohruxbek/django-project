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
