from django.db import models
from django.core.exceptions import ValidationError

class BookRecord(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    isbn = models.CharField(max_length=13, unique=True)
    published_date = models.DateField()
    genre = models.CharField(max_length=100)
    date_added = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if not all([self.title, self.author, self.isbn, self.published_date, self.genre]):
            raise ValidationError("All fields are required.")
        if not self.isbn.isdigit() or len(self.isbn) not in (10, 13):
            raise ValidationError("ISBN must be 10 or 13 digits.")

    def __str__(self):
        return self.title