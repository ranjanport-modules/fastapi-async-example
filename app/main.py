import os
import time
from datetime import datetime

from dotenv import load_dotenv
from sqlalchemy.sql.expression import select

load_dotenv()

from fastapi import FastAPI
from sqlalchemy.orm import Session
from typing import List, Optional
from fastapi import Depends, HTTPException, Query
from app.models import *
from app.database import get_db, USE_ASYNC, AsyncSession

app = FastAPI()

if USE_ASYNC:
    # Async endpoints
    @app.get("/products/", response_model=List[ProductBase])
    async def read_products(db: AsyncSession = Depends(get_db)):
        print("Request received at: ", datetime.now())
        result = await db.execute(select(Product).limit(1000))
        return result.scalars().all()



else:
    # Sync endpoints
    @app.get("/products/", response_model=List[ProductBase])
    async def read_products(db: Session = Depends(get_db)):
        print("Request received at: ", datetime.now())
        return db.query(Product).limit(1000)


    @app.get("/productslist/", response_model=List[ProductBase])
    def read_products(db: Session = Depends(get_db)):
        print("Request received at: ", datetime.now())
        return db.query(Product).limit(1000)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)