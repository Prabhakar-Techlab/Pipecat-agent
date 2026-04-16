# pipecat-quickstart

This project is a Pipecat-based voice assistant centered on `server/bot.py`.

The active app flow runs through Pipecat using `SmallWebRTC` for browser-based voice interaction.

The current pipeline is:

`Audio input -> Deepgram STT -> keyword processor -> Groq LLM -> Cartesia TTS -> audio output`

## What This Project Includes

- Deepgram speech-to-text
- Groq LLM with a voice-friendly system prompt
- Cartesia text-to-speech
- Silero VAD for turn detection
- A custom `KeywordProcessor` that logs matched keywords from transcripts
- MongoDB helper utilities for storing bot configuration
- Pipecat Cloud deployment files

## Project Structure

```text
pipecat-quickstart/
|-- README.md
`-- server/
    |-- bot.py                # Main Pipecat bot pipeline for SmallWebRTC
    |-- keyword_processor.py  # Custom transcript keyword logger
    |-- DB.py                 # MongoDB connection and config lookup helpers
    |-- testDB.py             # Seeds a sample bot config into local MongoDB
    |-- pyproject.toml        # Python dependencies
    |-- uv.lock               # Locked dependency versions
    |-- Dockerfile            # Container image for Pipecat Cloud
    |-- pcc-deploy.toml       # Pipecat Cloud deployment config
    `-- .env.example          # Environment variable template
```

## Requirements

- Python 3.10+
- `uv`
- API keys for:
  - Deepgram
  - Groq
  - Cartesia
- Optional:
  - MongoDB for storing bot configs

## Setup

1. Move into the server directory:

```bash
cd server
```

2. Install dependencies:

```bash
uv sync
```

3. Create your environment file:

```bash
cp .env.example .env
```

4. Update `.env` with the keys your chosen flow needs.

## Environment Variables

The checked-in `.env.example` is inherited from the generated starter and includes some unused entries. Based on the current code, these variables matter most:

### Required For The Current Bot

```env
DEEPGRAM_API_KEY=
GROQ_API_KEY=
CARTESIA_API_KEY=
CARTESIA_VOICE_ID=
```

### Optional

```env
MONGODB_URI=mongodb://localhost:27017
```

Notes:

- `OPENAI_API_KEY` is present in `.env.example`, but the current bot implementation uses `GroqLLMService`, not OpenAI.
- `DAILY_*` variables are also present in `.env.example`, but the active transport code is `SmallWebRTC`. The old Daily transport is commented out in `server/bot.py`.

## Running The Project

### Run The Bot

Use this for the main Pipecat bot flow:

```bash
uv run bot.py
```

This starts the assistant using `SmallWebRTCTransport`.

## MongoDB Support

`server/DB.py` provides helpers to connect to MongoDB and fetch a bot config by `bot_id`.

`server/testDB.py` inserts a sample bot config into a local MongoDB database named `pipecat_agents`:

```bash
uv run testDB.py
```

At the moment, the runtime bot pipeline is configured directly inside `server/bot.py`; the Mongo helper exists for future or external config-driven usage.

## How The Bot Behaves

- The bot transcribes user speech with Deepgram using the `nova-3` model
- It sends the conversation to Groq using `llama-3.3-70b-versatile`
- It speaks responses with Cartesia
- It uses Silero VAD to detect when the user starts and stops speaking
- When a client becomes ready, the bot begins by introducing itself
- The `KeywordProcessor` logs transcript matches such as `hmm` and `okay`

## Deployment

This repo includes Pipecat Cloud deployment files for the bot runtime:

- `server/Dockerfile`
- `server/pcc-deploy.toml`

The current Dockerfile installs dependencies and copies `bot.py`, which matches the current bot-focused project scope.

## Dependencies

Main Python dependencies are declared in `server/pyproject.toml`:

- `pipecat-ai`
- `pipecatcloud`
- `pymongo`

Development tools:

- `ruff`
- `pyright`

## Notes

- There are both `.venv` and `venv` directories inside `server/`; they are local environments and not part of the application source.
- The root folder is not currently a Git repository in this workspace snapshot, so project commands should be run from the local files directly.
