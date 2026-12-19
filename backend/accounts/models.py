from django.db import models
import uuid
from pathlib import Path
import random
from django.conf import settings

def randomise_default_avatar():
    folder_path = Path(settings.MEDIA) / "default-avatars"

    try:
        file_paths = [f for f in folder_path.iterdir() if f.is_file()]
    except FileNotFoundError:
        return "Couldnt find folder path - expected path - backend/media/default-avatars/"

    if len(file_paths)>0:
        return random.choice(file_paths)
    else:
        raise ValueError("No. of file path is 0 or less than 0")


class Room(models.Model):
    room_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    is_active=models.BooleanField(default=True)

    def __str__(self):
        return f"Room_id= {self.room_id} - Room_status= {self.is_active}"

class PlayerData(models.Model):

    avatar_path=Path(settings.MEDIA) / "avatars"

    player_name = models.CharField(max_length=30)
    uid = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    avatar = models.ImageField(upload_to=f"{avatar_path}",default=randomise_default_avatar,blank=True)
    position = models.PositiveIntegerField(null=False,blank=False)
    room=models.ForeignKey(Room, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.uid} - {self.player_name}"



