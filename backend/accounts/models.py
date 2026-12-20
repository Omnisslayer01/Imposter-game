from django.db import models
import uuid
import random
from django.conf import settings

def randomise_default_avatar():
    folder_path = settings.MEDIA_ROOT / "default-avatars"

    try:
        file_paths = [f.name for f in folder_path.iterdir() if f.is_file()]
    except FileNotFoundError:
        raise FileNotFoundError("Couldnt find folder path - expected path - backend/media/default-avatars/")
    
    if len(file_paths)>0:
        image=random.choice(file_paths)
        return f"default-avatars/{image}"
    else:
        raise ValueError("No. of file path is 0 or less than 0")


class Room(models.Model):
    room_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    is_active=models.BooleanField(default=True)

    def __str__(self):
        return f"Room_id= {self.room_id} - Room_status= {self.is_active}"

class PlayerData(models.Model):
    player_name = models.CharField(max_length=30)
    uid = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    avatar = models.ImageField(upload_to="avatars",default=randomise_default_avatar,blank=True)
    position = models.PositiveIntegerField(null=False,blank=False)
    room=models.ForeignKey(Room, on_delete=models.CASCADE)

    class Meta:
        ordering=["position"]

    def __str__(self):
        return f"{self.uid} - {self.player_name}"



