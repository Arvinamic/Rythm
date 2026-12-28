# RHYTHM STRIKE V3 — AI Instrument Separation

V3 adds a real server-side source-separation workflow using Demucs `htdemucs_6s`, which produces six aligned stems: guitar, piano, drums, vocals, bass and other. The browser then loads those stems into Web Audio, lets the player solo or play all stems, and generates instrument-specific charts.

## Run locally

Requirements: Python 3.10/3.11 recommended, FFmpeg installed and available on PATH, and enough RAM/disk space for Demucs. A GPU is helpful but not required; CPU processing can be slow.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
uvicorn server:app --host 127.0.0.1 --port 8000
```

Open `index.html` in a browser (or serve the repository with a static web server). In the AI Separation panel, use backend URL `http://127.0.0.1:8000`, choose an audio file, and click **Separate Instruments**. The first run downloads the pretrained model and may take a while.

For a phone or another device, the browser must be able to reach the backend host. Do not expose this unauthenticated development API directly to the public internet. Put it behind authentication, HTTPS, upload limits, rate limiting and storage cleanup before deploying publicly. Configure allowed browser origins with `CORS_ORIGINS` and upload size with `MAX_UPLOAD_MB`.

## Important limitations

- Demucs' six-source model returns guitar, piano, drums, bass, vocals and an "other" stem. Separation is AI estimation; bleed and artifacts are normal.
- The chart generator uses audio transient/onset estimates snapped to a BPM grid. It is a chart-drafting aid, not a perfect transcription system. Edit charts in-game.
- V3 browser chart library uses localStorage; exporting JSON is the portable backup.
- This repository does not include model weights or copyrighted music. Demucs downloads its pretrained weights when first run.

## API

- `GET /api/health`
- `POST /api/separate` multipart form field `file`
- `GET /api/jobs/{job_id}` returns queued/processing/complete/failed and output stem URLs
- `GET /outputs/{job_id}/{stem}.wav` serves separated audio
