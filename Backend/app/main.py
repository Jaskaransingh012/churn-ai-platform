from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import users, auth

# Create FastAPI instance
app = FastAPI(
    title="My API",
    description="FastAPI backend",
    version="1.0.0"
)

# Configure CORS (for Next.js frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Next.js dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI Backend"}

# Health check
@app.get("/health")
async def health_check():
    return {"status": "healthy"}
