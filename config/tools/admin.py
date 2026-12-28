from django.contrib import admin
from .models import Category, Tool, ToolImage

class ToolImageInline(admin.TabularInline):
    model = ToolImage
    extra = 1

@admin.register(Tool)
class ToolAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'owner',
        'category',
        'listing_type',
        'status',
        'is_available',
    )

    list_filter = ('listing_type', 'status', 'category')
    search_fields = ('title', 'description', 'location')
    inlines = [ToolImageInline]

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

admin.site.register(ToolImage)