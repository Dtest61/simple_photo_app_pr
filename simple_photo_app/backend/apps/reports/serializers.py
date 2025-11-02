from rest_framework import serializers
from .models import Photo
import hashlib

class PhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Photo
        fields = ['id','file','uploaded_at', 'checksum', 'file_size', 'original_filename', 'is_video'] #'image',←削除した
        read_only_fields = ('uploaded_at', 'checksum', 'file_size', 'is_video')

    def create(self, validated_data):
        request = self.context['request']
        f = validated_data['file'] 
        size = getattr(f, 'size', None)
        original_name = f.name  # アップロード時の元の名前

        # 画像のSHA256を計算
        sha = hashlib.sha256()
        for chunk in f.chunks():
            sha.update(chunk)
        f.seek(0)  # 保存前にポインタ戻す
        checksum = sha.hexdigest()

        # 既存があればそれを返す（重複保存しない）
        exists = Photo.objects.filter(user=request.user, checksum=checksum).first()
        if exists:
            return exists

        return Photo.objects.create(
            user=request.user,
            file=f,
            checksum=checksum,
            file_size=size,
            original_filename=original_name  # ここで保存
        )