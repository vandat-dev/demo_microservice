from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Thêm root_path ở đây
app = FastAPI(root_path="/service-b")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Service B (Team B)", "port": 8001}