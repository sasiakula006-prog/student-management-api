from fastapi import FastAPI,middleware,Request
from fastapi.middleware.cors import CORSMiddleware
from routers import students as student_router
from routers import auth as auth_router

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
    return {"status" : "running"}

@app.middleware("http")
async def a_middleware(request : Request , call_next):
    print(f'Request received: {request.method} {request.url.path}')
    response = await call_next(request)
    print(f'Response sent: {response.status_code}')
    return response
