from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
import json

def login_page(request):
    return render(request, 'Login.html')

@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')

        if username == "admin" and password == "123":
            return JsonResponse({"message": "Muvaffaqiyatli kirdingiz!", "status": "success"})
        return JsonResponse({"message": "Foydalanuvchi nomi yoki parol xato!", "status": "error"})
    return JsonResponse({"message": "Method not allowed"}, status=405)