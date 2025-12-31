from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import os

from .bazi_calculator import BaZiCalculator
from .ai_service import AIService

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Services
bazi_calc = BaZiCalculator()
ai_service = AIService()

class UserInput(BaseModel):
    gender: str # "male" or "female"
    year: int
    month: int
    day: int
    time_known: bool
    hour: Optional[int] = 0
    minute: Optional[int] = 0

@app.post("/api/calculate")
async def calculate_bazi(input_data: UserInput):
    gender_code = 1 if input_data.gender == "male" else 0
    
    # If time is unknown, we might default to 12:00 or handle specifically
    # For now, we use the provided hour/minute (which might be 0 if unknown)
    # Ideally, we should indicate in the result that the Hour Pillar is inaccurate.
    
    bazi_result = bazi_calc.calculate(
        input_data.year, 
        input_data.month, 
        input_data.day, 
        input_data.hour, 
        input_data.minute, 
        gender_code
    )
    
    
    if not input_data.time_known:
        # Clear hour pillar data when time is unknown
        bazi_result["four_pillars"]["hour"] = None
        bazi_result["ten_gods"]["hour_stem"] = ""
        bazi_result["ten_gods"]["hour_branch"] = ""
        
        # Clear hour pillar in detailed structures
        if "pillars_with_elements" in bazi_result:
            bazi_result["pillars_with_elements"]["hour"] = {
                "stem": "",
                "stem_element": "",
                "branch": "",
                "branch_element": "",
                "stem_ten_god": ""
            }
        
        if "hidden_stems_with_elements" in bazi_result:
            bazi_result["hidden_stems_with_elements"]["hour"] = []

    # Generate AI Profiling
    profiling = ai_service.generate_profiling(bazi_result)
    
    return {
        "bazi": bazi_result,
        "profiling": profiling
    }

# Mount static files
# We mount the frontend directory to serve static files
# Ensure the directory exists
frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
if os.path.exists(frontend_path):
    app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")

if __name__ == "__main__":
    import uvicorn
    # Use the string "backend.main:app" to enable reload
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
