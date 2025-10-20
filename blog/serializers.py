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

