import asyncio
import websockets
import json
import random

async def send_data():

    
    uri = "ws://localhost:8080/ws/edge"
    while True:
        try:
            async with websockets.connect(uri, ping_interval=10, ping_timeout=10) as ws:
                print("Conectado al backend")

                while True:
                    
                    #parse IOT-XX
                    
                    number = random.randint(0, 1)
                    
                    deviceId = f"IOT-{number:02d}"
                    print("Generando datos para el dispositivo:", deviceId)
                    data = {
                        "deviceId": deviceId,
                        "bpm": random.randint(60, 100),
                        "spo2": random.randint(90, 100),
                        "bpSystolic": random.randint(110, 130),
                        "bpDiastolic": random.randint(70, 90)
                    }

                    await ws.send(json.dumps(data))
                    print("Enviado:", data)
                    await asyncio.sleep(2)

        except Exception as e:
            print("❌ Error de conexión:", e)
            print("🔄 Reintentando en 3 segundos...")
            await asyncio.sleep(3)
            
asyncio.run(send_data())