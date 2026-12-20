from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

    
from django.conf import settings
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Tool(models.Model):

    LISTING_TYPES = [
        ('free_borrowing', 'Free Borrowing'),
        ('paid_rental', 'Paid Rental'),
        ('sale', 'For Sale'),
        ('donation', 'Donation'),
    ]

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('paused', 'Paused'),
    ]

    title = models.CharField(max_length=150)

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tools'
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='tools'
    )

    description = models.TextField()

    listing_type = models.CharField(
        max_length=20,
        choices=LISTING_TYPES
    )

    rental_price = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    sale_price = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    location = models.CharField(max_length=150)

    is_available = models.BooleanField(default=True)

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='draft'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class ToolImage(models.Model):
    tool = models.ForeignKey(
        Tool,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(upload_to='tool_images/')

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image for {self.tool.title}"