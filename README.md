# RHYTHM STRIKE V4 — Performance Studio

V4 builds on the V3 AI stem-separation workflow and adds performance/practice controls to the six-lane rhythm game.

## V4 features

- Practice playback speed: 50%, 75%, 100%, 125% and 150%, with the note highway synchronized to the adjusted audio rate.
- Seek bar for jumping through a song during practice.
- Per-stem volume and mute controls for guitar, piano, drums, vocals, bass and other.
- Tap-tempo helper to estimate BPM from repeated taps.
- Timing calibration offset (milliseconds) for adjusting hit judgement to a display/input setup.
- Three judgement grades: Perfect, Great and Good, with score/combo tracking.
- Four chart difficulty presets, lane editor, local chart library and JSON import/export.
- Demucs `htdemucs_6s` backend for six-source separation.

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
- Timing calibration affects note judgement, while practice speed changes both the audio playback rate and the chart clock.
- The V4 chart library uses browser localStorage. Export JSON for portable backups.
- Model weights and copyrighted music are not included. Demucs downloads pretrained weights on first use.

## API

- `GET /api/health`
- `POST /api/separate` multipart form field `file`
- `GET /api/jobs/{job_id}` returns queued/processing/complete/failed and output stem URLs
- `GET /outputs/{job_id}/{stem}.wav` serves separated audio
