# RHYTHM STRIKE V5 — Replay & Records

V5 adds a local competitive layer to the V4 six-lane rhythm game.

## V5 features

- Session judgement log with lane, event time, chart time and hit offset.
- Exportable replay log as JSON.
- Local personal records by song, difficulty and instrument mode.
- Performance ranks (S/A/B/C/D) based on hit accuracy.
- Combo score multipliers: x1.2 from 5 combo, x1.5 from 15, and x2 from 30.
- Export the current chart as a standard MIDI file (six lane pitches).
- V3/V4/V5 chart-library migration when loading saved charts.
- Retains practice speed, seeking, tap tempo, timing calibration, stem volume/mute, chart editing and AI stem separation.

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

Open `index.html` in a browser (or serve the repository with a static web server). In the AI Separation panel, use backend URL `http://127.0.0.1:8000`, choose an audio file, and click **Separate Instruments**. The first run downloads the pretrained model and may take a while.

For a phone or another device, the browser must be able to reach the backend host. Do not expose this unauthenticated development API directly to the public internet. Put it behind authentication, HTTPS, rate limiting and storage cleanup before deploying publicly. Configure allowed browser origins with `CORS_ORIGINS` and upload size with `MAX_UPLOAD_MB`.

## Important limitations

- Demucs' six-source model returns guitar, piano, drums, bass, vocals and an "other" stem. Separation is AI estimation; bleed and artifacts are normal.
- The chart generator uses audio transient/onset estimates snapped to a BPM grid. It is a chart-drafting aid, not a perfect transcription system. Edit charts to polish timing.
- The BPM helper is tap-based; it does not yet infer tempo automatically from the entire song.
- The MIDI export maps six lanes to six pitches; it is a playable chart representation, not a transcription of the original instrument notes.
- Replay export records judgements and offsets; it does not yet re-simulate the audio/gameplay as a video replay.
- Personal records and chart libraries are stored in browser localStorage and are local to that browser. Export chart/replay JSON for backups.
- Model weights and copyrighted music are not included. Demucs downloads pretrained weights on first use.

## API

- `GET /api/health`
- `POST /api/separate` multipart form field `file`
- `GET /api/jobs/{job_id}` returns queued/processing/complete/failed and output stem URLs
- `GET /outputs/{job_id}/{stem}.wav` serves separated audio
