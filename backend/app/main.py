from fastapi import FastAPI
app = FastAPI ( title=" customer suppport agent", description = "an ai powered customer support automation system", version="1.0.0")
@app.get("/health") # route decorator. 
def health_check():
    return {"status": "healthy"}