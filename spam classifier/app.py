# create api (fastapi, flask)

from fastapi import FastAPI, Request , Form
from fastapi.responses import HTMLResponse 
from fastapi.templating import Jinja2Templates
import joblib ,re 
from email_data import init_db,insert_prediction
templates = Jinja2Templates(directory="templates") 



model = joblib.load('models/multinomialnaivebayes.lb')
bow_obj = joblib.load('models/countvectorizer.lb')


templates = Jinja2Templates(directory='templates')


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
    
    original_content = emailContent.strip()
    model_input = re.sub(r'[^a-zA-Z ]', '', original_content.lower())

    transformed_input = bow_obj.transform([model_input])   # embedding 
    prediction_label = model.predict(transformed_input)[0]
    result = {'1': 'SPAM', '0': 'HAM'}.get(str(prediction_label), 'Null')  # maping the labels 

    insert_prediction(original_content, result)
    return templates.TemplateResponse(
        request=request,
        name='home.html',
        context={'output': result, 'submitted_text': original_content},
    )

