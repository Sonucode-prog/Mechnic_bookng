from fastapi import FastAPI


app = FastAPI(
    title="Instant Mechanic Operations API",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Instant Mechanic Operations API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }