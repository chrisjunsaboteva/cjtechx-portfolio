
import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView, FormView

from .forms import ContactForm
from .models import (
    Profile,
    Skill,
    Project,
    Service,
    Education,
    Experience,
    Certification,
    Training,
    Award,
)


logger = logging.getLogger(__name__)


class HomeView(TemplateView):
    template_name = "pages/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["profile"] = Profile.objects.first()
        context["featured_projects"] = Project.objects.filter(
            is_published=True,
            is_featured=True,
        )[:3]
        context["skills"] = Skill.objects.filter(
            is_active=True,
        )[:6]
        context["services"] = Service.objects.filter(
            is_active=True,
        )[:3]

        return context


class AboutView(TemplateView):
    template_name = "pages/about.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["profile"] = Profile.objects.first()
        context["skills"] = Skill.objects.filter(is_active=True)
        context["education"] = Education.objects.all()
        context["experience"] = Experience.objects.all()
        context["certifications"] = Certification.objects.all()
        context["trainings"] = Training.objects.all()
        context["awards"] = Award.objects.all()

        return context


class ProjectListView(ListView):
    model = Project
    template_name = "pages/projects.html"
    context_object_name = "projects"
    paginate_by = 9

    def get_queryset(self):
        return Project.objects.filter(is_published=True)


class ProjectDetailView(DetailView):
    model = Project
    template_name = "pages/project_detail.html"
    context_object_name = "project"
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        return Project.objects.filter(
            is_published=True,
        ).prefetch_related("images")


class ContactView(FormView):
    template_name = "pages/contact.html"
    form_class = ContactForm
    success_url = reverse_lazy("portfolio:contact")

    def form_valid(self, form):
        contact_message = form.save()

        profile = Profile.objects.first()

        recipient_email = (
            profile.email
            if profile and profile.email
            else settings.EMAIL_HOST_USER
        )

        if not recipient_email:
            logger.error(
                "Contact message #%s was saved, but no recipient email is configured.",
                contact_message.pk,
            )

            messages.warning(
                self.request,
                "Your message was saved, but email notifications are not configured yet.",
            )

            return super().form_valid(form)

        subject = f"CjTechx Portfolio - {contact_message.subject}"

        email_body = (
            "You have received a new message through your CjTechx portfolio.\n\n"
            f"Name: {contact_message.name}\n"
            f"Email: {contact_message.email}\n"
            f"Subject: {contact_message.subject}\n\n"
            "Message:\n"
            f"{contact_message.message}\n\n"
            f"Message ID: {contact_message.pk}"
        )

        try:
            send_mail(
                subject=subject,
                message=email_body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[recipient_email],
                fail_silently=False,
            )

            messages.success(
                self.request,
                "Your message has been sent successfully. I will get back to you soon.",
            )

        except Exception:
            logger.exception(
                "Email notification failed for contact message #%s.",
                contact_message.pk,
            )

            messages.warning(
                self.request,
                "Your message was saved, but the email notification could not be sent. Please try again later.",
            )

        return super().form_valid(form)

def custom_403(request, exception=None):
    from django.shortcuts import render
    return render(request, "errors/403.html", status=403)


def custom_404(request, exception=None):
    from django.shortcuts import render
    return render(request, "errors/404.html", status=404)


def custom_500(request):
    from django.shortcuts import render
    return render(request, "errors/500.html", status=500)
