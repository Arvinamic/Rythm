# RIFF — Mobile Music Tiles

RIFF is a mobile-first falling-tile rhythm game. Import an audio file, generate a playable chart locally, choose 4, 5 or 6 lanes, and tap the tiles as they reach the hit line.

## Run it

### GitHub Pages
Enable GitHub Pages for the `main` branch and repository root, then open the published site on your phone. The game is a static web app; local song playback and chart generation run in the browser.

### Local
Serve this folder with any static HTTP server and open `index.html`. Audio decoding uses the browser Web Audio API.

## Gameplay
- Import browser-supported audio files (MP3, WAV, M4A, OGG, AAC, FLAC; actual support depends on the browser).
- Generate an onset-based chart locally without AI.
- Choose 4, 5 or 6 lanes and Easy, Normal or Hard density.
- Tap anywhere in a lane to hit a note near the timing window.
- Play, pause and restart the song.

## Instrument modes and optional AI
Full Song mode uses the original imported audio. Guitar, piano, drums, bass and vocals modes are intended for AI-separated stems. To enable them, enter the URL of a running compatible backend and use **Separate Instruments with AI**. The included FastAPI server exposes `POST /api/separate` and `GET /api/jobs/{job_id}`; it uses Demucs and requires Python, dependencies and FFmpeg. Static hosting such as GitHub Pages cannot run this backend itself.

## Current limitations
- Local chart generation detects approximate audio onsets; it is not professional beat tracking or transcription.
- Notes are distributed across selected lanes for arcade gameplay, not identified as exact instrument notes.
- Instrument-specific playback requires successful AI separation and a reachable backend.
- Browser audio codec support varies by device.
- No account or cloud song storage is included; imported audio is processed locally unless the user explicitly sends it to the configured AI backend.
