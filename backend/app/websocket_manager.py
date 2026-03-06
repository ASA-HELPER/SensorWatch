from fastapi import WebSocket

class ConnectionManager:

    def __init__(self):
        self.active_connections = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        print("Client connected")

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        print("Client disconnected")

    async def broadcast(self, data):
        dead = []

        for connection in self.active_connections:
            try:
                await connection.send_json(data)
            except:
                dead.append(connection)

        for conn in dead:
            self.active_connections.remove(conn)

manager = ConnectionManager()