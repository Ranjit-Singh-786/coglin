# create api (fastapi, flask)

from fastapi import FastAPI, Request , Form
from fastapi.responses import HTMLResponse 
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="templates") 


app  = FastAPI()


@app.get('/', response_class=HTMLResponse, name='home')
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name='home.html',
        context={},
    )



@app.post("/prediction",response_class=HTMLResponse, name='prediction')
async def prediction(request: Request,emailContent:str=Form(...)):
    print(emailContent)
    return emailContent


