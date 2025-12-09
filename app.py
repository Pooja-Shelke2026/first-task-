from fastapi import FastAPI
from database import Base, engine
from routes.student import router as student_router

app = FastAPI()

# Create tables
Base.metadata.create_all(bind=engine)

# Include Routes
app.include_router(student_router)

@app.get("/")
def root():
    return {"message": "API is working"}
