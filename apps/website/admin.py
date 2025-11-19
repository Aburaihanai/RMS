from django.contrib import admin
from django.utils.html import format_html
from .models import (
    WebsiteSettings, CarouselSlide, Gallery, GalleryImage, 
    PageContent, Announcement, ContentVersion
)

# Website Settings Admin
@admin.register(WebsiteSettings)
class WebsiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['school_name', 'updated_at', 'color_preview']
    readonly_fields = ['updated_at', 'color_preview']
    
    fieldsets = [
        ('Basic Information', {
            'fields': ['school_name', 'logo', 'favicon']
        }),
        ('Colors', {
            'fields': ['primary_color', 'secondary_color', 'color_preview']
        }),
        ('Contact Information', {
            'fields': ['about_text', 'contact_email', 'contact_phone', 'address']
        }),
    ]

    def has_add_permission(self, request):
        return False if self.model.objects.count() > 0 else super().has_add_permission(request)

    def color_preview(self, obj):
        if obj.primary_color and obj.secondary_color:
            return format_html(
                '<div style="display: flex; gap: 10px;">'
                '<div style="width: 50px; height: 30px; background: {}; border: 1px solid #ccc;"></div>'
                '<div style="width: 50px; height: 30px; background: {}; border: 1px solid #ccc;"></div>'
                '</div>',
                obj.primary_color, obj.secondary_color
            )
        return "No colors set"
    color_preview.short_description = "Color Preview"

# Carousel Slide Admin
@admin.register(CarouselSlide)
class CarouselSlideAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active', 'image_preview', 'created_at']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'description']
    actions = ['activate_slides', 'deactivate_slides']

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 50px; height: 30px; object-fit: cover;" />', obj.image.url)
        return "No image"
    image_preview.short_description = "Preview"

    def activate_slides(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} slides activated.')
    activate_slides.short_description = "Activate selected slides"

    def deactivate_slides(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} slides deactivated.')
    deactivate_slides.short_description = "Deactivate selected slides"

# Gallery Image Inline
class GalleryImageInline(admin.TabularInline):
    model = GalleryImage
    extra = 3
    fields = ['image', 'caption', 'image_preview']
    readonly_fields = ['image_preview']

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 50px; height: 50px; object-fit: cover;" />', obj.image.url)
        return "No image"
    image_preview.short_description = "Preview"

# Gallery Admin
@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ['name', 'image_count', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']
    inlines = [GalleryImageInline]
    actions = ['activate_galleries', 'deactivate_galleries']

    def image_count(self, obj):
        return obj.images.count()
    image_count.short_description = "Images"

    def activate_galleries(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} galleries activated.')
    activate_galleries.short_description = "Activate selected galleries"

    def deactivate_galleries(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} galleries deactivated.')
    deactivate_galleries.short_description = "Deactivate selected galleries"

# Gallery Image Admin
@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['gallery', 'caption', 'image_preview', 'uploaded_at']
    list_filter = ['gallery', 'uploaded_at']
    search_fields = ['caption', 'gallery__name']
    readonly_fields = ['uploaded_at']

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 50px; height: 50px; object-fit: cover;" />', obj.image.url)
        return "No image"
    image_preview.short_description = "Preview"

# Content Version Inline
class ContentVersionInline(admin.TabularInline):
    model = ContentVersion
    extra = 0
    readonly_fields = ['version_number', 'created_at']
    can_delete = False

    def has_add_permission(self, request, obj=None):
        return False

# Page Content Admin
@admin.register(PageContent)
class PageContentAdmin(admin.ModelAdmin):
    list_display = ['title', 'page', 'order', 'is_active', 'updated_at']
    list_editable = ['order', 'is_active']
    list_filter = ['page', 'is_active', 'created_at']
    search_fields = ['title', 'content']
    readonly_fields = ['created_at', 'updated_at']
    inlines = [ContentVersionInline]
    actions = ['create_version', 'activate_content', 'deactivate_content']

    def save_model(self, request, obj, form, change):
        # Create version before saving
        if change:
            current_versions = ContentVersion.objects.filter(page_content=obj)
            version_number = current_versions.count() + 1
            ContentVersion.objects.create(
                page_content=obj,
                title=obj.title,
                content=obj.content,
                version_number=version_number
            )
        super().save_model(request, obj, form, change)

    def create_version(self, request, queryset):
        for content in queryset:
            current_versions = ContentVersion.objects.filter(page_content=content)
            version_number = current_versions.count() + 1
            ContentVersion.objects.create(
                page_content=content,
                title=content.title,
                content=content.content,
                version_number=version_number
            )
        self.message_user(request, f'Versions created for {queryset.count()} content items.')
    create_version.short_description = "Create version for selected content"

    def activate_content(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} content items activated.')
    activate_content.short_description = "Activate selected content"

    def deactivate_content(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} content items deactivated.')
    deactivate_content.short_description = "Deactivate selected content"

# Announcement Admin - SIMPLIFIED VERSION
@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'start_date', 'end_date', 'is_active', 'is_current_display']
    list_editable = ['is_active']  # This should work now
    list_filter = ['is_active', 'start_date', 'end_date']  # Fixed: using actual fields
    search_fields = ['title', 'content']
    readonly_fields = ['created_at']
    actions = ['activate_announcements', 'deactivate_announcements']

    def is_current_display(self, obj):
        return obj.is_current
    is_current_display.boolean = True
    is_current_display.short_description = "Currently Active"

    def activate_announcements(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} announcements activated.')
    activate_announcements.short_description = "Activate selected announcements"

    def deactivate_announcements(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} announcements deactivated.')
    deactivate_announcements.short_description = "Deactivate selected announcements"

# Content Version Admin
@admin.register(ContentVersion)
class ContentVersionAdmin(admin.ModelAdmin):
    list_display = ['page_content', 'version_number', 'created_at']
    list_filter = ['page_content__page', 'created_at']
    search_fields = ['page_content__title', 'content']
    readonly_fields = ['page_content', 'title', 'content', 'version_number', 'created_at']

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False