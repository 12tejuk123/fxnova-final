from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from config.database import init_db
from routes import auth, dashboard, fx, transaction, track

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Connect to DB
    await init_db()
    print("Database connected")
    yield
    # Shutdown
    print("Shutting down")

app = FastAPI(title="FxNova API", version="1.0.0", lifespan=lifespan)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(auth.router, prefix="/api")
app.include_router(dashboard.router, prefix="/api/dashboard")
app.include_router(fx.router, prefix="/api")
app.include_router(transaction.router, prefix="/api")
app.include_router(track.router, prefix="/api/track")

@app.get("/")
async def root():
    return {"message": "FxNova API is online", "docs": "/docs"}
