from django.shortcuts import render
from django.views.generic import TemplateView

# def home_page_view(request):
#     context = {
#         "inventory_list": ["Widget 1", "Widget 2", "Widget 3"],
#         "greeting": "THAnk you FOR visitING.",
#     }
#     return render(request, "home.html", context)


class HomePageView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["inventory_list"] = ["Widget 1", "Widget 2", "Widget 3"]
        context["greeting"] = "THAnk you FOR visitING."
        return context


class AboutPageView(TemplateView):
    template_name = "about.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["contact_address"] = "123 Main Street"
        context["phone_number"] = "555-555-555"
        return context
