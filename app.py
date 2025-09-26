from flask_openapi3 import OpenAPI, Info, Tag
from flask import redirect
from urllib.parse import unquote

from sqlalchemy.exc import IntegrityError

from model import Session, Livro, Bookmark
from logger import logger
from schemas import *
from flask_cors import CORS

# Para documentação automática da API
info = Info(title="Minha API", version="1.0.0")
app = OpenAPI(__name__, info=info)
CORS(app)

# definindo tags
home_tag = Tag(name="Documentação", description="Seleção de documentação: Swagger, Redoc ou RapiDoc")
livro_tag = Tag(name="Livro", description="Adição, visualização e remoção de livros à base")
bookmark_tag = Tag(name="Bookmark", description="Adição de um bookmark (comentário e página) a um livro cadastrado na base")

# Escolha da documentação
@app.get('/', tags=[home_tag])
def home():
    return redirect('/openapi')



@app.post('/livro', tags=[livro_tag],
          responses={"200": LivroViewSchema, "409": ErrorSchema, "400": ErrorSchema})
def add_livro(form: LivroSchema):
    """Adiciona um novo Livro à base de dados

    Retorna uma representação do livro e seus bookmarks associados.
    """
    livro = Livro(
        titulo=form.titulo,
        autoria=form.autoria,
        editora=form.editora,
        ano=form.ano)
    logger.debug(f"Adicionando livro: '{livro.titulo}'")
    try:
        session = Session()
        session.add(livro)
        session.commit()
        logger.debug(f"Adicionado livro: '{livro.titulo}'")
        return apresenta_livro(livro), 200
    except IntegrityError:
        error_msg = "Livro de mesmo título já salvo na base :/"
        logger.warning(f"Erro ao adicionar livro '{livro.titulo}', {error_msg}")
        return {"message": error_msg}, 409
    except Exception:
        error_msg = "Não foi possível salvar novo livro :/"
        logger.warning(f"Erro ao adicionar livro '{livro.titulo}', {error_msg}")
        return {"message": error_msg}, 400



@app.get('/livros', tags=[livro_tag],
         responses={"200": ListagemLivrosSchema, "404": ErrorSchema})
def get_livros():
    """Faz a busca por todos os livros cadastrados

    Retorna uma representação da listagem de livros.
    """
    logger.debug(f"Coletando livros ")
    session = Session()
    livros = session.query(Livro).all()
    if not livros:
        return {"livros": []}, 200
    else:
        logger.debug(f"%d livros encontrados" % len(livros))
        return apresenta_livros(livros), 200



@app.get('/livro', tags=[livro_tag],
         responses={"200": LivroViewSchema, "404": ErrorSchema})
def get_livro(query: LivroBuscaSchema):
    """Faz a busca por um Livro a partir do título

    Retorna uma representação do livro e seus bookmarks associados.
    """
    livro_titulo = query.titulo
    logger.debug(f"Coletando dados sobre livro '{livro_titulo}'")
    session = Session()
    livro = session.query(Livro).filter(Livro.titulo == livro_titulo).first()
    if not livro:
        error_msg = "Livro não encontrado na base :/"
        logger.warning(f"Erro ao buscar livro '{livro_titulo}', {error_msg}")
        return {"message": error_msg}, 404
    else:
        logger.debug(f"Livro encontrado: '{livro.titulo}'")
        return apresenta_livro(livro), 200



@app.delete('/livro', tags=[livro_tag],
            responses={"200": LivroDelSchema, "404": ErrorSchema})
def del_livro(query: LivroBuscaSchema):
    """Deleta um Livro a partir do título informado

    Retorna uma mensagem de confirmação da remoção.
    """
    livro_titulo = unquote(query.titulo)
    logger.debug(f"Deletando livro '{livro_titulo}'")
    session = Session()
    
    # Busca o livro primeiro para permitir que o cascade funcione
    livro = session.query(Livro).filter(Livro.titulo == livro_titulo).first()
    
    if livro:
        # Deleta o objeto livro, acionando o cascade para os bookmarks
        session.delete(livro)
        session.commit()
        logger.debug(f"Deletado livro '{livro_titulo}' e seus bookmarks associados")
        return {"message": "Livro removido", "titulo": livro_titulo}
    else:
        error_msg = "Livro não encontrado na base :/"
        logger.warning(f"Erro ao deletar livro '{livro_titulo}', {error_msg}")
        return {"message": error_msg}, 404



@app.post('/bookmark', tags=[bookmark_tag],
          responses={"200": LivroViewSchema, "404": ErrorSchema})
def add_bookmark(form: BookmarkSchema):
    """Adiciona um novo bookmark a um livro cadastrado na base identificado pelo id

    Retorna uma representação do livro e seus bookmarks associados.
    """
    livro_id = form.livro_id
    logger.debug(f"Adicionando bookmark ao livro #{livro_id}")
    session = Session()
    livro = session.query(Livro).filter(Livro.id == livro_id).first()
    if not livro:
        error_msg = "Livro não encontrado na base :/"
        logger.warning(f"Erro ao adicionar bookmark ao livro '{livro_id}', {error_msg}")
        return {"message": error_msg}, 404
    bookmark = Bookmark(texto=form.texto, pagina=form.pagina)
    bookmark.livro = livro_id
    livro.adiciona_bookmark(bookmark)
    session.commit()
    logger.debug(f"Adicionado bookmark ao livro #{livro_id}")
    return apresenta_livro(livro), 200

@app.delete('/bookmark', tags=[bookmark_tag],
           responses={"200": BookmarkDelSchema, "404": ErrorSchema})
def del_bookmark(query: BookmarkBuscaSchema):
    """Deleta um Bookmark a partir do ID informado

    Retorna uma mensagem de confirmação da remoção.
    """
    bookmark_id = query.id
    logger.debug(f"Deletando bookmark #{bookmark_id}")
    session = Session()
    bookmark = session.query(Bookmark).filter(Bookmark.id == bookmark_id).first()
    if not bookmark:
        error_msg = "Bookmark não encontrado na base :/"
        logger.warning(f"Erro ao deletar bookmark #{bookmark_id}, {error_msg}")
        return {"message": error_msg}, 404
    
    session.delete(bookmark)
    session.commit()
    logger.debug(f"Deletado bookmark #{bookmark_id}")
    return {"message": "Bookmark removido", "id": bookmark_id}


if __name__ == "__main__":
    app.run(debug=True)
