from fastapi import FastAPI
from fastapi.responses import RedirectResponse

app = FastAPI(title="Product Catalog API")


@app.get("/hello")
async def hello():
    return {"message": "Hello, World!"}

@app.get("/ping")
async def ping():
    return {"status": "pong"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)