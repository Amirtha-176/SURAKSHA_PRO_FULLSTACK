from fastapi import WebSocket

class Hub:
    def __init__(self):
        self.clients = set()

    async def connect(self, ws: WebSocket):
        await ws.accept()
        self.clients.add(ws)

    def remove(self, ws):
        self.clients.discard(ws)

    async def broadcast(self, data):
        dead = []
        for ws in list(self.clients):
            try:
                await ws.send_json(data)
            except:
                dead.append(ws)
        for ws in dead:
            self.remove(ws)

hub = Hub()
