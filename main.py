# main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import POSTGRES_API
from config import DATABASE_CONFIG
from routes import reward_routes 


app = FastAPI()




@app.on_event("startup")
def startup():  
    db = POSTGRES_API(**DATABASE_CONFIG)
    print('creating')
    db.create_tables()

app.include_router(reward_routes.router, prefix="/reward")



if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)