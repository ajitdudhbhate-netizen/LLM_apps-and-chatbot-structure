add_routes = None
try:
    add_routes = __import__('langserve', fromlist=['add_routes']).add_routes
except ImportError:  # pragma: no cover
    pass

from fastapi import FastAPI  # type: ignore
from pydantic import BaseModel  # type: ignore
from langchain_core.prompts import PromptTemplate  # type: ignore
from langchain_core.output_parsers import StrOutputParser  # type: ignore
from langchain_groq import ChatGroq  # type: ignore
from dotenv import load_dotenv  # type: ignore


load_dotenv()

app = FastAPI()

if add_routes is not None:
    _ = add_routes


class TranslationRequest(BaseModel):
    lang: str
    text: str


@app.get('/hello')
def hello():
    return {"message": "Hello , how are you ?"}


@app.post('/llm')
def translate(request: TranslationRequest):
    llm = ChatGroq(model='llama-3.1-8b-instant')

    prompt = PromptTemplate(
        template='Translate the text: {text} from english to {lang}',
        input_variables=['text', 'lang'],
    )

    parser = StrOutputParser()

    chain = prompt | llm | parser

    result = chain.invoke({'text': request.text, 'lang': request.lang})

    return {'translation': result}
