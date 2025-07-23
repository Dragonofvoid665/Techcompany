from rest_framework.response import Response
from rest_framework.decorators import api_view, APIView
from rest_framework import status
from lading.models import *
from lading.serializers import *
from django.shortcuts import get_object_or_404
from rest_framework.generics import ListAPIView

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

class CategoryView(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers

class Card_List(ListAPIView):
    queryset = Card.objects.all()
    serializer_class = Card_ListSerializers

@api_view(['GET'])
def Card_details(request,card_id):
    card = get_object_or_404(Card,  id=card_id)
    serializer = Card_detailsSerializers(card,context={'request':request})
    return Response(serializer.data)

