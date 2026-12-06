from fastapi import FastAPI

app = FastAPI()

#app.include_router()

@app.get("/")
def get():
    return {"message" : " Feeling doing impossible things"}