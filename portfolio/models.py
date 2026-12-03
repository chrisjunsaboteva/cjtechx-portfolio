
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Profile(models.Model):
    full_name = models.CharField(
        max_length=150,
        default="Chrisjun S. Sabote",
    )
    profession = models.CharField(
        max_length=200,
        default="Aspiring IT Professional",
    )
    headline = models.CharField(
        max_length=200,
        default="Technical Support Specialist | Web Developer",
    )
    short_bio = models.TextField(
        blank=True,
        help_text="A short introduction for your homepage.",
    )
    biography = models.TextField(
        blank=True,
        help_text="Your complete professional biography.",
    )
    email = models.EmailField(
        default="",
        blank=True,
    )
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(
        max_length=150,
        default="Guinsiliban, Camiguin, Philippines",
    )
    profile_image = models.ImageField(
        upload_to="profile/",
        blank=True,
        null=True,
    )
    resume = models.FileField(
        upload_to="resume/",
        blank=True,
        null=True,
    )
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    is_available = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.full_name


class Skill(models.Model):

    class Category(models.TextChoices):
        TECHNICAL = "technical", "Technical Skills"
        DESIGN = "design", "Design Skills"
        PRODUCTIVITY = "productivity", "Productivity Skills"
        SOFT = "soft", "Soft Skills"

    name = models.CharField(max_length=100)
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.TECHNICAL,
    )
    proficiency = models.PositiveSmallIntegerField(
        default=50,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )
    description = models.CharField(max_length=255, blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name = "Skill"
        verbose_name_plural = "Skills"

    def __str__(self):
        return f"{self.name} ({self.proficiency}%)"


class Project(models.Model):

    class Category(models.TextChoices):
        WEB = "web", "Web Development"
        DESIGN = "design", "Graphic Design"
        SYSTEM = "system", "System Development"
        OTHER = "other", "Other Projects"

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.WEB,
    )
    short_description = models.CharField(max_length=255)
    description = models.TextField()
    challenge = models.TextField(blank=True)
    solution = models.TextField(blank=True)
    outcome = models.TextField(blank=True)
    technologies = models.CharField(
        max_length=500,
        blank=True,
        help_text="Separate technologies with commas.",
    )
    featured_image = models.ImageField(
        upload_to="projects/",
        blank=True,
        null=True,
    )
    live_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "-created_at"]
        verbose_name = "Project"
        verbose_name_plural = "Projects"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            candidate = base_slug
            counter = 1

            while Project.objects.filter(
                slug=candidate
            ).exclude(pk=self.pk).exists():
                counter += 1
                candidate = f"{base_slug}-{counter}"

            self.slug = candidate

        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse(
            "portfolio:project_detail",
            kwargs={"slug": self.slug},
        )

    def __str__(self):
        return self.title


class ProjectImage(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="images",
    )
    image = models.ImageField(upload_to="projects/gallery/")
    caption = models.CharField(max_length=200, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order"]
        verbose_name = "Project Image"
        verbose_name_plural = "Project Images"

    def __str__(self):
        return f"Image for {self.project.title}"


class Service(models.Model):
    title = models.CharField(max_length=150)
    icon = models.CharField(
        max_length=50,
        blank=True,
        help_text="Optional icon name.",
    )
    description = models.TextField()
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "title"]
        verbose_name = "Service"
        verbose_name_plural = "Services"

    def __str__(self):
        return self.title


class Education(models.Model):
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=200)
    field_of_study = models.CharField(max_length=150, blank=True)
    description = models.TextField(blank=True)
    start_date = models.DateField()
    end_date = models.DateField(
        blank=True,
        null=True,
    )
    is_current = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-start_date"]
        verbose_name = "Education"
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Experience(models.Model):
    position = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)
    location = models.CharField(max_length=150, blank=True)
    employment_type = models.CharField(
        max_length=100,
        blank=True,
        help_text="Example: Internship, Employment, or Volunteer.",
    )
    description = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField(
        blank=True,
        null=True,
    )
    is_current = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-start_date"]
        verbose_name = "Experience"
        verbose_name_plural = "Experiences"

    def __str__(self):
        return f"{self.position} - {self.organization}"


class Certification(models.Model):
    name = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    date_issued = models.DateField(
        blank=True,
        null=True,
    )
    expiry_date = models.DateField(
        blank=True,
        null=True,
    )
    credential_id = models.CharField(max_length=150, blank=True)
    credential_url = models.URLField(blank=True)
    certificate_image = models.ImageField(
        upload_to="certifications/",
        blank=True,
        null=True,
    )
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-date_issued"]
        verbose_name = "Certification"
        verbose_name_plural = "Certifications"

    def __str__(self):
        return self.name


class Training(models.Model):
    title = models.CharField(max_length=200)
    provider = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    start_date = models.DateField(
        blank=True,
        null=True,
    )
    end_date = models.DateField(
        blank=True,
        null=True,
    )
    hours = models.PositiveIntegerField(
        default=0,
        help_text="Total training hours.",
    )
    certificate_file = models.FileField(
        upload_to="training/",
        blank=True,
        null=True,
    )
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-start_date"]
        verbose_name = "Training"
        verbose_name_plural = "Trainings"

    def __str__(self):
        return self.title


class Award(models.Model):
    title = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    date_received = models.DateField(
        blank=True,
        null=True,
    )
    award_image = models.ImageField(
        upload_to="awards/",
        blank=True,
        null=True,
    )
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-date_received"]
        verbose_name = "Award"
        verbose_name_plural = "Awards"

    def __str__(self):
        return self.title


class ContactMessage(models.Model):

    class Status(models.TextChoices):
        NEW = "new", "New"
        READ = "read", "Read"
        REPLIED = "replied", "Replied"

    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.NEW,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"

    def __str__(self):
        return f"{self.name} - {self.subject}"
