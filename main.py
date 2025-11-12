from fastapi.responses import RedirectResponse
from sqlalchemy.exc import IntegrityError
from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Field, SQLModel, create_engine, Session, select
import random
from fastapi.middleware.cors import CORSMiddleware
import string


app = FastAPI()


DIGITOS_URL_DESTINO = 5
CARACTERES = list(string.ascii_letters) + [str(i) for i in range(0, 10)]


sqlite_arquivo = "database.db"
sqlite_caminho = f"sqlite:///{sqlite_arquivo}"


engine = create_engine(sqlite_caminho, echo=True)

origins = [
    "http://127.0.0.1:5173",
    "http://localhost:5173"

]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       
    allow_credentials=True,       
    allow_methods=["*"],     
    allow_headers=["*"],         
)

def get_session():
    with Session(engine) as session:
        yield session


class UrlEncurtado(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    url_original: str 
    url_encurtada: str = Field(unique=True)

class Url_Recebido(SQLModel):
    url: str


def gerar_url_encurtada(url_original: str) -> UrlEncurtado:
    url_destino: str = ''.join(random.choices(CARACTERES, k=DIGITOS_URL_DESTINO))
    url_encurtada: UrlEncurtado = UrlEncurtado(url_original = url_original, url_encurtada = url_destino)
    return url_encurtada
    

@app.get("/{url}")
def acessar_url(url: str, session: Session  = Depends(get_session)):
    query_url_original = select(UrlEncurtado).where(UrlEncurtado.url_encurtada == url)
    resultado_url_original = session.exec(query_url_original).first()
    if not resultado_url_original:
        raise HTTPException(status_code=404, detail=f"URL: {url} encurtada não encontrada")
    return RedirectResponse(resultado_url_original.url_original)


@app.post("/gerar", response_model=str)
def gerar_url(dados: Url_Recebido, session: Session  = Depends(get_session)):
    while True:
        try:
            url_gerada = gerar_url_encurtada(dados.url)
            session.add(url_gerada)
            session.commit()
            break
        except IntegrityError:
            session.rollback()
            continue
        
    return  url_gerada.url_encurtada

