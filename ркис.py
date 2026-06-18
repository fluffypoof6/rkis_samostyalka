from fastapi import FastAPI
import random
import psutil

app = FastAPI()

@app.get("/status")
def status():
    return {"API is working"}

@app.get("/pc")
def status_pc():
    return {
        "cpu_percent": psutil.cpu_percent(interval=1),
        "memory": {
            "total": psutil.virtual_memory().total,
            "used": psutil.virtual_memory().used,
            "available": psutil.virtual_memory().available,
            "percent": psutil.virtual_memory().percent
        },
    }

@app.get("/random-number")
def random_number():
    return {"number":random.randint(1, 10000000000)}

@app.get("/sayhello")
def sayhello(name: str):
    return {"message":f"Привет, {name}"}