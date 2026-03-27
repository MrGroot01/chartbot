import os
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@csrf_exempt
def chatbot(request):

    # ✅ Optional: allow GET for testing
    if request.method == "GET":
        return JsonResponse({"message": "Chatbot API working ✅"})

    if request.method == "POST":

        try:
            data = json.loads(request.body)
            user_msg = data.get("message")

            if not user_msg:
                return JsonResponse({"error": "Message required"})

            # 🔥 NEW API (BEST)
            response = client.responses.create(
                model="gpt-4.1-mini",
                input=f"You are an ecommerce assistant. {user_msg}"
            )

            reply = response.output[0].content[0].text

            return JsonResponse({"reply": reply})

        except Exception as e:
            return JsonResponse({"error": str(e)})

    return JsonResponse({"error": "Invalid request"})