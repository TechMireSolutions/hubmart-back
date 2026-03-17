import json
from channels.generic.websocket import AsyncWebsocketConsumer

class InventoryConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # Authenticate Admin here (Check scopes, etc)
        # Simplified for now
        self.group_name = 'admin_inventory_group'
        
        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name
        )
        
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.group_name,
            self.channel_name
        )

    # Receive message from room group
    async def inventory_update(self, event):
        product_id = event['product_id']
        new_stock = event['new_stock']
        is_low_stock = event['is_low_stock']

        # Send message to WebSocket
        await self.send(text_data=json.dumps({
            'product_id': product_id,
            'new_stock': new_stock,
            'is_low_stock': is_low_stock,
            'timestamp': str(event.get('timestamp', ''))
        }))

class OrderConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.group_name = 'admin_orders_group'
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def new_order(self, event):
        # Triggered from post_save of Order (could add another signal)
        await self.send(text_data=json.dumps(event['order_data']))
