from fastapi import FastAPI
import uvicorn
app = FastAPI()

@app.get("/")
async def home():
    return {"message":"welcome!!!!"}

@app.get("/sysName")
async  def system_name():
    return {"message":"System Name is Roselia"}

if __name__ == '__main__':
   
    uvicorn.run("01start:app", host="127.0.0.1", port=8080, reload=True)