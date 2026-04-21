from django.contrib import admin

from apps.chat.models import ChatMessage, ChatSession

admin.site.register(ChatSession)
admin.site.register(ChatMessage)
