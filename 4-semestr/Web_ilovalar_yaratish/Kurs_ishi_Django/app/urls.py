from django.urls import path
from django.views.generic import TemplateView

from .views import login_view, login_page

urlpatterns = [
    path('login/', login_view, name='login'),
    path('', login_page, name='login_page'),
    path('index/', TemplateView.as_view(template_name='index.html'), name='index'),
]