from django.db import models
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()


class Photo(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE) #"カスタムユーザー紐付け"
    #image = models.ImageField(upload_to='photos/')
    file = models.FileField(upload_to='uploads/', null=True, blank=True)
    checksum = models.CharField(max_length=64, db_index=True, blank=True, null=True)  # 追加
    file_size = models.PositiveBigIntegerField(blank=True, null=True)                 # 任意
    #owner = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='photos')  # ← 追加！)
    original_filename = models.CharField(max_length=255, blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    @property
    def is_video(self):
        if self.file:
            ext = str(self.file.name).lower().split('.')[-1]
            return ext in ['mp4', 'mov', 'avi', 'mkv']
        return False

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'checksum'], name='unique_user_checksum')
        ]

    def __str__(self):
        return f"Photo {self.id} - {self.uploaded_at}"
    

