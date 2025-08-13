from rest_framework.response import Response
from rest_framework.decorators import api_view, APIView
from rest_framework import status
from lading.models import *
from lading.serializers import *
from django.shortcuts import get_object_or_404
from rest_framework.generics import ListAPIView
from django.core.mail import EmailMessage
from django.conf import settings
from django.contrib.staticfiles import finders
import os
import threading 
class Main_pageView(ListAPIView):
    queryset = Main_page.objects.all()
    serializer_class = Main_pageSerializers

class ServviceView(ListAPIView):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializers

class About_usView(ListAPIView):
    queryset = About_us.objects.all()
    serializer_class = About_usSerializers

class Main_videoView(ListAPIView):
    queryset = Main_video.objects.all()
    serializer_class = Main_VideoSerializers

class Card_List(ListAPIView):
    queryset = Card.objects.all()
    serializer_class = Card_ListSerializers

class Tech_ServicesView(ListAPIView):
    queryset = Tech_Services.objects.all()
    serializer_class = Tech_ServicesSerializers

class UpgradeView(ListAPIView):
    queryset = Upgrade.objects.all()
    serializer_class = Upgrade_itemsSerializers

class Description_of_main_pageView(ListAPIView):
    queryset = Description_of_main_page.objects.all()
    serializer_class = Description_of_main_pageSerializers

class Office_service_maintenanceView(ListAPIView):
    queryset = Office_service_maintenance.objects.all()
    serializer_class = Office_service_maintenanceSerializers   

class Optom_buyView(ListAPIView):
    queryset = Optom_buy.objects.all()
    serializer_class = Optom_buySerializers
    

PDF_MAP = {
    'оптом': os.path.join(settings.BASE_DIR, 'static', 'PDF', 'ALL.pdf'),
    'разнос': os.path.join(settings.BASE_DIR, 'static', 'PDF', 'backend.pdf'),
}

def send_mail_async(email_message):
    try:
        email_message.send()
    except Exception as e:
        print("Email send error:", e)

class SendCategoryPDFAPIView(APIView):
    def post(self, request):
        serializer = SendCategoryPDFSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        email = serializer.validated_data['email']
        category = serializer.validated_data['category']
        rel_path = PDF_MAP.get(category)
        if not rel_path:
            return Response({"error": "Неподдерживаемая категория"}, status=status.HTTP_400_BAD_REQUEST)
        subject = f"Каталог — {category}"
        body = "В приложении вы найдёте PDF-каталог."
        mail = EmailMessage(subject=subject, body=body, from_email=settings.EMAIL_HOST_USER, to=[email])
        pdf_path = PDF_MAP.get(category)
        if not os.path.exists(pdf_path):
            return Response({"error": "PDF не найден"}, status=status.HTTP_404_NOT_FOUND)
        mail.attach_file(pdf_path)
        threading.Thread(target=send_mail_async, args=(mail,)).start()
        return Response({"status": f"PDF для {category} отправлен на {email}"}, status=status.HTTeP_200_OK)
