from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
import time
import requests
from django.core.cache import cache
from django.views.decorators.cache import cache_page
from .tasks import sendEmail

# def send_email(request):
#     time.sleep(3)
#     return HttpResponse("<h1>Done Sending</h1>")

def send_email(request):
    sendEmail.delay()
    return HttpResponse("<h1>Done Sending</h1>")


# def test(request):
#     if cache.get("test_delay_api") is None:
#         response = requests.get(
#             "https://3f159c7e-ce4d-4ee9-8332-8d12d9a60000.mock.pstmn.io/test/delay/5"
#         )
#         cache.set("test_delay_api", response.json())
 
#     return JsonResponse(cache.get("test_delay_api"))

@cache_page(60)
def test(request):

    response = requests.get(
        "https://3f159c7e-ce4d-4ee9-8332-8d12d9a60000.mock.pstmn.io/test/delay/5"
    )
    return JsonResponse(response.json())