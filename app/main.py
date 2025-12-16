from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi import Request
import yaml



app = FastAPI()
# Serve static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")
# Serve HTML file
def load_html():
    with open("app/templates/index.html", "r") as f:
        return f.read()
@app.get("/", response_class=HTMLResponse)
def home():
    return load_html()
@app.post("/convert")
async def convert_yaml(request: Request):
    data = await request.json()
    yaml_text = data.get("yaml_text", "")
    try:
        json_data = yaml.safe_load(yaml_text)
        return {"json": json_data}
    except yaml.YAMLError as e:
        return {"error": str(e)}