import os, uuid, shutil, subprocess, threading
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

ROOT = Path(__file__).parent.resolve()
DATA = ROOT / "data"
OUT = DATA / "outputs"
INBOX = DATA / "uploads"
for p in (OUT, INBOX): p.mkdir(parents=True, exist_ok=True)
app = FastAPI(title="RHYTHM STRIKE V3 Separation API")
origins = os.getenv("CORS_ORIGINS", "*").split(",")
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_methods=["*"], allow_headers=["*"])
app.mount("/outputs", StaticFiles(directory=str(OUT)), name="outputs")
jobs = {}
MAX_BYTES = int(os.getenv("MAX_UPLOAD_MB", "100")) * 1024 * 1024
ALLOWED = {".mp3", ".wav", ".flac", ".m4a", ".ogg", ".aac"}

def run_demucs(job_id: str, source: Path, work: Path):
    job = jobs[job_id]
    try:
        job.update(status="processing", progress=8, message="Loading htdemucs_6s model…")
        cmd = ["python", "-m", "demucs", "-n", "htdemucs_6s", "--out", str(work), str(source)]
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        for line in proc.stdout:
            line = line.strip()
            if line:
                job["message"] = line[-180:]
                # Demucs output doesn't expose reliable percentage; report active processing.
                job["progress"] = min(88, job.get("progress", 8) + 1)
        code = proc.wait()
        if code != 0:
            raise RuntimeError("Demucs exited with code " + str(code) + ". Check FFmpeg and model installation.")
        candidates = list(work.rglob("*.wav"))
        wanted = {"vocals", "drums", "bass", "guitar", "piano", "other"}
        found = {p.stem: p for p in candidates if p.stem in wanted}
        missing = wanted - set(found)
        if missing:
            raise RuntimeError("Model output is missing stems: " + ", ".join(sorted(missing)))
        target = OUT / job_id
        target.mkdir(parents=True, exist_ok=True)
        tracks = []
        for name in ("guitar", "piano", "drums", "vocals", "bass", "other"):
            dest = target / (name + ".wav")
            shutil.copy2(found[name], dest)
            tracks.append({"name": name, "url": f"/outputs/{job_id}/{name}.wav"})
        job.update(status="complete", progress=100, message="Six aligned stems are ready.", tracks=tracks)
    except Exception as exc:
        job.update(status="failed", message="Separation failed.", error=str(exc))
    finally:
        try: source.unlink(missing_ok=True)
        except Exception: pass
        shutil.rmtree(work, ignore_errors=True)

@app.get("/api/health")
def health():
    return {"ok": True, "model": "htdemucs_6s", "max_upload_mb": MAX_BYTES // (1024*1024)}

@app.post("/api/separate")
async def separate(file: UploadFile = File(...)):
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED:
        raise HTTPException(400, "Unsupported audio type. Use MP3, WAV, FLAC, M4A, OGG or AAC.")
    job_id = uuid.uuid4().hex
    source = INBOX / f"{job_id}{suffix}"
    size = 0
    try:
        with source.open("wb") as out:
            while True:
                chunk = await file.read(1024 * 1024)
                if not chunk: break
                size += len(chunk)
                if size > MAX_BYTES:
                    raise HTTPException(413, f"File exceeds {MAX_BYTES // (1024*1024)} MB limit.")
                out.write(chunk)
    except Exception:
        source.unlink(missing_ok=True)
        raise
    work = DATA / ("work-" + job_id)
    jobs[job_id] = {"id": job_id, "status": "queued", "progress": 2, "message": "Queued for separation."}
    threading.Thread(target=run_demucs, args=(job_id, source, work), daemon=True).start()
    return {"id": job_id, "status": "queued"}

@app.get("/api/jobs/{job_id}")
def get_job(job_id: str):
    job = jobs.get(job_id)
    if not job: raise HTTPException(404, "Job not found. Jobs are held in server memory.")
    return job
