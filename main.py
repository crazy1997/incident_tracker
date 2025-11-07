import uvicorn
from app.interface import app
from app.core.logging import setup_logging

setup_logging()
app = app.create_app()

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=False)