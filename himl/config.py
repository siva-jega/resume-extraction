from fastapi import FastAPI

PORT = 9000
HOST = "localhost"

app = FastAPI(docs_url="/test", redoc_url=None)
