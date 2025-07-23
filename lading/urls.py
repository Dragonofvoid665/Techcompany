from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from lading import views

urlpatterns = [
    path('main_page/',views.Main_pageView.as_view()),
    path('about_us/',views.About_usView.as_view()),
    path('main_video/',views.Main_videoView.as_view()),
    path('category/',views.CategoryView.as_view()),
    path('card_list/',views.Card_List.as_view()),
    path('card_details/<int:card_id>/',views.Card_details),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
