from django.db import models

class Media(models.Model):
    title = models.TextField()
    description = models.TextField()
    published_year = models.IntegerField()
    status = models.TextField()
    # reviews = models.TextField()  # Likely need an object
    # platforms = models.TextField()  # Predesigned list
    link = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    priority = models.IntegerField()
    # tags = models.TextField()  # Likely need an object

class Reviews(models.Model):
    pass

class Tags(models.Model):
    pass
