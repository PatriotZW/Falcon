from fastapi import FastAPI

#app = FastAPI()
app = FastAPI(
    title="Project Falcon API",
    version="0.1.0",
    description="PECK Business Platform Backend"
)

@app.get("/health")
def health_check():
    return {"status": "healthy", "project": "Project Falcon"}