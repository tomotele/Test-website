from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

app = FastAPI(title="MiniTube API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Video(BaseModel):
    id: str
    title: str
    description: str
    thumbnailUrl: str
    videoUrl: str
    views: int
    channelId: str
    channelName: str
    uploadedAt: str
    tags: List[str] = []

class Channel(BaseModel):
    id: str
    name: str
    handle: str
    description: str
    subscribers: int
    avatarUrl: str

VIDEOS = [
    Video(
        id="1",
        title="How I built a mini YouTube clone",
        description="A quick walkthrough of the full stack app.",
        thumbnailUrl="https://picsum.photos/seed/video1/640/360",
        videoUrl="https://www.w3schools.com/html/mov_bbb.mp4",
        views=120034,
        channelId="c1",
        channelName="Sly Labs",
        uploadedAt="2026-06-01T10:00:00Z",
        tags=["react", "python", "fastapi"],
    ),
    Video(
        id="2",
        title="Top 10 app ideas for 2026",
        description="A quick list of starter projects.",
        thumbnailUrl="https://picsum.photos/seed/video2/640/360",
        videoUrl="https://www.w3schools.com/html/movie.mp4",
        views=98321,
        channelId="c2",
        channelName="Build Mode",
        uploadedAt="2026-05-30T16:00:00Z",
        tags=["ideas", "coding"],
    ),
    Video(
        id="3",
        title="Daily trends explained in 5 minutes",
        description="A trending-style demo feed video.",
        thumbnailUrl="https://picsum.photos/seed/video3/640/360",
        videoUrl="https://www.w3schools.com/html/mov_bbb.mp4",
        views=508831,
        channelId="c3",
        channelName="Trend Watch",
        uploadedAt="2026-05-29T08:00:00Z",
        tags=["trends", "social"],
    ),
]

CHANNELS = {
    "c1": Channel(id="c1", name="Sly Labs", handle="@slylabs", description="Building cool stuff.", subscribers=15200, avatarUrl="https://i.pravatar.cc/150?img=12"),
    "c2": Channel(id="c2", name="Build Mode", handle="@buildmode", description="Fast project demos.", subscribers=28100, avatarUrl="https://i.pravatar.cc/150?img=32"),
    "c3": Channel(id="c3", name="Trend Watch", handle="@trendwatch", description="What’s hot right now.", subscribers=77500, avatarUrl="https://i.pravatar.cc/150?img=47"),
}

@app.get("/api/health")
def health():
    return {"ok": True, "time": datetime.utcnow().isoformat() + "Z"}

@app.get("/api/videos")
def list_videos():
    return VIDEOS

@app.get("/api/videos/{video_id}")
def get_video(video_id: str):
    for video in VIDEOS:
        if video.id == video_id:
            return video
    raise HTTPException(status_code=404, detail="Video not found")

@app.get("/api/channels/{channel_id}")
def get_channel(channel_id: str):
    channel = CHANNELS.get(channel_id)
    if not channel:
        raise HTTPException(status_code=404, detail="Channel not found")
    return channel

@app.get("/api/search")
def search(q: str = Query("", min_length=1)):
    needle = q.lower()
    results = [v for v in VIDEOS if needle in v.title.lower() or needle in v.description.lower() or any(needle in t.lower() for t in v.tags)]
    return results

@app.get("/api/trending")
def trending():
    return sorted(VIDEOS, key=lambda v: v.views, reverse=True)
