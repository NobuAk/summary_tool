from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from summarize import summarize

# FastAPIアプリ作成
app = FastAPI()

# FastAPIで表示するHTMLを指定
templates = Jinja2Templates(directory="templates")


class InputText(BaseModel):
    text: str

# ---------------------------------------------
# ルートページ（GET /）
# ---------------------------------------------
# ブラウザでhttp://127.0.0.1.8000を開いたときに実行される
# index.htmlを返して画面を表示する
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    # templates.TemplateResponseを使ってHTMLを返す
    # {"request": request} はJinja2がHTML内でrequestを使えるようにするため
    return templates.TemplateResponse("index.html", {"request": request})

# ---------------------------------------------
# 要約API（POST /summarize）
# ---------------------------------------------
# フロント側から文章を送信して要約結果を返す
@app.post("/summarize")
def run_summarize(data: InputText):
    result = summarize(data.text)
    return {"summary": result if result else "要約に失敗しました"}