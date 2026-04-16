import json
import os
import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI, WebSocket, Request
from fastapi.responses import HTMLResponse
from loguru import logger
from pipecat.transports.websocket.fastapi import FastAPIWebsocketTransport, FastAPIWebsocketParams
from pipecat.serializers.twilio import TwilioFrameSerializer
from pipecat.audio.vad.silero import SileroVADAnalyzer
from bot import run_bot

load_dotenv(override=True)

app = FastAPI()


@app.post("/incoming-call")
async def incoming_call(request: Request):
    host = request.headers.get("host", "localhost:8765")
    return HTMLResponse(
        content=f'<?xml version="1.0" encoding="UTF-8"?><Response><Connect><Stream url="wss://{host}/ws"/></Connect><Pause length="40"/></Response>',
        media_type="application/xml",
    )


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    logger.info("Twilio WebSocket connected")

    # Wait for Twilio's "start" message to get stream_sid and call_sid
    stream_sid = ""
    call_sid = ""
    while True:
        msg = json.loads(await websocket.receive_text())
        if msg["event"] == "start":
            stream_sid = msg["start"]["streamSid"]
            call_sid = msg["start"]["callSid"]
            logger.info(f"Twilio stream started: {stream_sid}")
            break

    transport = FastAPIWebsocketTransport(
        websocket=websocket,
        params=FastAPIWebsocketParams(
            audio_in_enabled=True,
            audio_out_enabled=True,
            audio_in_sample_rate=8000,
            audio_out_sample_rate=8000,
            serializer=TwilioFrameSerializer(
                stream_sid=stream_sid,
                call_sid=call_sid,
                account_sid=os.getenv("TWILIO_ACCOUNT_SID"),
                auth_token=os.getenv("TWILIO_AUTH_TOKEN"),
            ),
            vad_enabled=True,
            vad_analyzer=SileroVADAnalyzer(sample_rate=8000),
        ),
    )
    await run_bot(transport)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8765)
