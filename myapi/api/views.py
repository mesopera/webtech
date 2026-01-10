from django.shortcuts import render
from .models import Message

def message_view(request):
    if request.method == "POST":
        msg = Message.objects.create(
            name=request.POST.get("name"),
            text=request.POST.get("text")
        )
        return render(request, "api/message.html", {
            "saved": True,
            "name": msg.name,
            "text": msg.text
        })

    return render(request, "api/message.html", {
        "saved": False
    })
