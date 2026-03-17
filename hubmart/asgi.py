"""
ASGI config for hubmart project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from django.urls import path
from core.consumers import InventoryConsumer, OrderConsumer

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hubmart.settings')

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(
        URLRouter([
            path("ws/admin/inventory/", InventoryConsumer.as_asgi()),
            path("ws/admin/orders/", OrderConsumer.as_asgi()),
        ])
    ),
})

