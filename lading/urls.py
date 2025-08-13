from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from lading import views

urlpatterns = [
    path('main_page/',views.Main_pageView.as_view()),
    path('about_us/',views.About_usView.as_view()),
    path('main_video/',views.Main_videoView.as_view()),
    path('cards/',views.Card_List.as_view()),
    path('send-mail/',views.SendCategoryPDFAPIView.as_view()),
    path('optom_buy/',views.Optom_buyView.as_view()),
    path('office_service/',views.Office_service_maintenanceView.as_view()),
    path('description_main/',views.Description_of_main_pageView.as_view()),
    path('upgrade/',views.UpgradeView.as_view()),
    path('tech_servoce/',views.Tech_ServicesView.as_view()),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
