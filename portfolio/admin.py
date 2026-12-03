
from django.contrib import admin
from django.utils.html import format_html

from .models import (
    Award,
    Certification,
    ContactMessage,
    Education,
    Experience,
    Profile,
    Project,
    ProjectImage,
    Service,
    Skill,
    Training,
)


# --------------------------------------------------
# ADMIN SITE CONFIGURATION
# --------------------------------------------------

admin.site.site_header = "CjTechx Administration"
admin.site.site_title = "CjTechx Admin Portal"
admin.site.index_title = "Portfolio Management Dashboard"


# --------------------------------------------------
# PROFILE ADMIN
# --------------------------------------------------

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "profession",
        "email",
        "location",
        "is_available",
    )

    list_filter = ("is_available",)

    search_fields = (
        "full_name",
        "profession",
        "email",
    )

    readonly_fields = ("updated_at",)

    fieldsets = (
        ("Personal Information", {
            "fields": (
                "full_name",
                "profession",
                "headline",
                "email",
                "phone",
                "location",
            )
        }),
        ("Biography", {
            "fields": (
                "short_bio",
                "biography",
            )
        }),
        ("Profile Media", {
            "fields": (
                "profile_image",
                "resume",
            )
        }),
        ("Social Media", {
            "fields": (
                "github_url",
                "linkedin_url",
                "facebook_url",
            )
        }),
        ("Availability", {
            "fields": (
                "is_available",
                "updated_at",
            )
        }),
    )

    def has_add_permission(self, request):
        return not Profile.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


# --------------------------------------------------
# SKILL ADMIN
# --------------------------------------------------

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "category",
        "proficiency",
        "is_active",
        "display_order",
    )

    list_filter = (
        "category",
        "is_active",
    )

    search_fields = ("name", "description")

    list_editable = (
        "proficiency",
        "is_active",
        "display_order",
    )

    ordering = ("display_order", "name")


# --------------------------------------------------
# PROJECT IMAGE INLINE
# --------------------------------------------------

class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1
    fields = (
        "image",
        "caption",
        "display_order",
        "image_preview",
    )
    readonly_fields = ("image_preview",)

    @admin.display(description="Image Preview")
    def image_preview(self, obj):
        if obj and obj.image:
            return format_html(
                '<img src="{}" width="100" height="70" '
                'style="object-fit:cover; border-radius:6px;" />',
                obj.image.url,
            )

        return "No image uploaded"


# --------------------------------------------------
# PROJECT ADMIN
# --------------------------------------------------

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "is_featured",
        "is_published",
        "display_order",
        "created_at",
    )

    list_filter = (
        "category",
        "is_featured",
        "is_published",
        "created_at",
    )

    search_fields = (
        "title",
        "short_description",
        "description",
        "technologies",
    )

    list_editable = (
        "is_featured",
        "is_published",
        "display_order",
    )

    prepopulated_fields = {
        "slug": ("title",),
    }

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    inlines = [ProjectImageInline]

    fieldsets = (
        ("Project Information", {
            "fields": (
                "title",
                "slug",
                "category",
                "short_description",
                "description",
                "featured_image",
            )
        }),
        ("Case Study", {
            "fields": (
                "challenge",
                "solution",
                "outcome",
            )
        }),
        ("Technologies and Links", {
            "fields": (
                "technologies",
                "live_url",
                "github_url",
            )
        }),
        ("Publishing Settings", {
            "fields": (
                "is_featured",
                "is_published",
                "display_order",
            )
        }),
        ("Timestamps", {
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )

    ordering = ("display_order", "-created_at")


# --------------------------------------------------
# SERVICE ADMIN
# --------------------------------------------------

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "icon",
        "is_active",
        "display_order",
    )

    list_filter = ("is_active",)

    search_fields = ("title", "description")

    list_editable = (
        "is_active",
        "display_order",
    )


# --------------------------------------------------
# EDUCATION ADMIN
# --------------------------------------------------

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = (
        "degree",
        "institution",
        "start_date",
        "end_date",
        "is_current",
    )

    list_filter = (
        "is_current",
        "institution",
    )

    search_fields = (
        "degree",
        "institution",
        "field_of_study",
    )

    ordering = ("-start_date",)


# --------------------------------------------------
# EXPERIENCE ADMIN
# --------------------------------------------------

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = (
        "position",
        "organization",
        "employment_type",
        "start_date",
        "end_date",
        "is_current",
    )

    list_filter = (
        "employment_type",
        "is_current",
        "organization",
    )

    search_fields = (
        "position",
        "organization",
        "description",
    )

    ordering = ("-start_date",)


# --------------------------------------------------
# CERTIFICATION ADMIN
# --------------------------------------------------

@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "issuer",
        "date_issued",
        "expiry_date",
    )

    list_filter = ("issuer",)

    search_fields = (
        "name",
        "issuer",
        "credential_id",
    )

    ordering = ("-date_issued",)


# --------------------------------------------------
# TRAINING ADMIN
# --------------------------------------------------

@admin.register(Training)
class TrainingAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "provider",
        "hours",
        "start_date",
        "end_date",
    )

    list_filter = ("provider",)

    search_fields = (
        "title",
        "provider",
        "description",
    )

    ordering = ("-start_date",)


# --------------------------------------------------
# AWARD ADMIN
# --------------------------------------------------

@admin.register(Award)
class AwardAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "issuer",
        "date_received",
    )

    list_filter = ("issuer",)

    search_fields = (
        "title",
        "issuer",
        "description",
    )

    ordering = ("-date_received",)


# --------------------------------------------------
# CONTACT MESSAGE ADMIN
# --------------------------------------------------

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "email",
        "subject",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "subject",
        "message",
    )

    list_editable = ("status",)

    readonly_fields = ("created_at",)

    date_hierarchy = "created_at"

    fieldsets = (
        ("Sender Information", {
            "fields": (
                "name",
                "email",
                "subject",
            )
        }),
        ("Message", {
            "fields": ("message",)
        }),
        ("Management", {
            "fields": (
                "status",
                "created_at",
            )
        }),
    )
