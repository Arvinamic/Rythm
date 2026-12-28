# RHYTHM STRIKE V6 — Song Lab

V6 adds a lightweight local player identity and song-library layer, plus pitch-aware MIDI chart export.

## V6 features

- Local player profile name used to scope personal records.
- Local song library for organizing song entries and chart sessions (audio files are not copied into browser storage).
- Pitch estimation on detected onset windows; generated chart notes store estimated MIDI pitches.
- MIDI export uses estimated pitches rather than a fixed lane-only pitch mapping.
- Retains six-source Demucs separation, six-lane rhythm gameplay, practice speed, seek, tap tempo, timing calibration, per-stem volume/mute, chart editor, JSON chart/replay export and local personal records.

## Run locally

Requirements: Python 3.10/3.11 recommended, FFmpeg installed and available on PATH, and enough RAM/disk space for Demucs. A GPU is helpful but not required; CPU processing can be slow.

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
uvicorn server:app --host 127.0.0.1 --port 8000
```

Open `index.html` in a browser (or serve the repository with a static web server). In the AI Separation panel, use backend URL `http://127.0.0.1:8000`, choose an audio file, and click **Separate Instruments**.

## Limitations

- Pitch estimation is a lightweight autocorrelation estimate around onset times, not a polyphonic transcription model. It may return octave errors or the strongest harmonic, especially for chords and dense mixes.
- Chord transcription and dedicated drum-hit classification are not yet implemented. The current chart generator still produces one note per detected onset per stem.
- The song library stores song metadata only; it does not persist audio files. Re-import audio to play it again after reloading the page.
- Profile, records, chart library and song metadata are stored in browser localStorage and are local to the current browser.
- MIDI output is an approximate pitch-aware game chart, not a faithful score transcription.
- Demucs' six-source model returns guitar, piano, drums, bass, vocals and other. Separation is approximate and can contain bleed/artifacts.
- Do not expose the unauthenticated development API directly to the public internet. Add authentication, HTTPS, rate limiting and storage cleanup before deployment.

## API

- `GET /api/health`
- `POST /api/separate` multipart form field `file`
- `GET /api/jobs/{job_id}`
- `GET /outputs/{job_id}/{stem}.wav`
