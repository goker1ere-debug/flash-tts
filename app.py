fromfastapi import FastAPI, \
    Response
import edge_tts
import io

app = \
    FastAPI()


@app.get("/tts")
async def \
        text_to_speech(text: \
                       str):
    communicate = (
        edge_tts.Communicate(
            text,
            "ar-EG-ShakirNeural",
        )
    )
    audio_data = (
        io.BytesIO()
    )
    async for chunk in (
        communicate.stream()
    ):
        if (
            chunk["type"]
            == "audio"
        ):
            audio_data.write(
                chunk["data"]
            )

    return Response(
        content=(
            audio_data.getvalue()
        ),
        media_type=(
            "audio/wav"
        ),
    )
