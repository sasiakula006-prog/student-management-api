from fastapi import FastAPI,Request
from fastapi.middleware.cors import CORSMiddleware
from routers import students as student_router
from routers import auth as auth_router
from logging_config import logger

origins = [
    "http://localhost:3000"
]


app = FastAPI()
app.include_router(student_router.route)
app.include_router(auth_router.route)

app.add_middleware(CORSMiddleware,
    allow_origins = origins,
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"]
    )


@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}

@app.get("/health")
def health_check():
    return {"status" : "online"}

@app.middleware("http")
async def a_middleware(request: Request, call_next):
    logger.info("Request received: %s %s", request.method, request.url.path)
    try:
        response = await call_next(request)
        logger.info("Response sent: %s", response.status_code)
        return response
    except Exception:
        logger.exception("Unhandled error processing request")
        raise

@app.get("/test-log")
def test_log():
    logger.info("Test endpoint accessed")
    logger.warning("This is a warning")
    return {"message": "Check terminal"}