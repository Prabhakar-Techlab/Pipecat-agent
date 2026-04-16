from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["pipecat_agents"]

bot_config = {
    "bot_id": "sales_bot_01",
    "name": "Sales Assistant",
    "stt": {
        "model": "nova-3",
        "language": "multi",
        "smart_format": True,
    },
    "llm": {
        "model": "llama-3.3-70b-versatile",
        "system_prompt": "You are a helpful sales assistant in a voice conversation. Your responses will be spoken aloud, so avoid emojis, bullet points, or other formatting that can't be spoken. Respond to what the user said in a creative, helpful, and brief way.",
    },
    "tts": {
        "voice_id": "71a7ad14-091c-4e8e-a314-022ece01c121",
    },
    "vad": {
        "confidence": 0.5,
        "start_secs": 0.3,
        "stop_secs": 0.8,
        "min_volume": 0.3,
    },

    "keywords": {
        "hmm": "thinking",
        "okay": "acknowledged",
    },
}

db["bot_configs"].delete_many({"bot_id": "sales_bot_01"})
result = db["bot_configs"].insert_one(bot_config)
print(f"Inserted bot config with id: {result.inserted_id}")
