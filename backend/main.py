from fastapi import FastAPI
from schemas import ProfileCreate

app = FastAPI()

@app.post("/profile")
def create_profile(profile: ProfileCreate):
    return {
        "message": "Profile Recieved",
        "full_name": profile.full_name,
        "bio": profile.bio,
        "location": profile.location
    }


