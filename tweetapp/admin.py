from django.contrib import admin
from .models import Tweet, UserProfile

class TweetAdmin(admin.ModelAdmin):
    # Liste görünümünde gösterilecek alanlar
    list_display = ('user', 'message_preview', 'created_at', 'total_likes')
    
    # Arama yapılabilecek alanlar
    search_fields = ('user__username', 'message')
    
    # Filtreleme seçenekleri
    list_filter = ('created_at', 'user')
    
    # Sayfa başına gösterilecek kayıt sayısı
    list_per_page = 20
    
    # Sıralama (en yeni önce)
    ordering = ('-created_at',)
    
    # Detay sayfasında salt okunur alanlar
    readonly_fields = ('created_at',)
    
    # Alan gruplama (detay sayfasında)
    fieldsets = (
        ('Tweet Bilgileri', {
            'fields': ('user', 'message')
        }),
        ('Sosyal', {
            'fields': ('likes',)
        }),
        ('Zaman Bilgisi', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def message_preview(self, obj):
        return obj.message[:50] + '...' if len(obj.message) > 50 else obj.message
    message_preview.short_description = 'Mesaj'

class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'location', 'created_at')
    search_fields = ('user__username', 'location')
    list_filter = ('created_at',)
    readonly_fields = ('created_at',)

admin.site.register(Tweet, TweetAdmin)
admin.site.register(UserProfile, UserProfileAdmin)