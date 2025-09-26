from pydantic import BaseModel
from typing import Optional, List
from model.livro import Livro
from model.bookmark import Bookmark

from schemas.bookmark import BookmarkSchema

class LivroSchema(BaseModel):
    """ Define como um novo livro a ser inserido deve ser representado """
    titulo: str
    autoria: str
    editora: Optional[str] = None
    ano: Optional[int] = None


class LivroBuscaSchema(BaseModel):
    """ Define como deve ser a estrutura que representa a busca. Que será
        feita apenas com base no título do livro.
    """
    titulo: str


class ListagemLivrosSchema(BaseModel):
    """ Define como uma listagem de livros será retornada.
    """
    livros:List[LivroSchema]


def apresenta_livros(livros: List[Livro]):
    """ Retorna uma representação do livro seguindo o schema definido em
        LivroViewSchema.
    """
    result = []
    for livro in livros:
        result.append({
            "titulo": livro.titulo,
            "autoria": livro.autoria,
            "editora": livro.editora,
            "ano": livro.ano,
        })

    return {"livros": result}


class LivroViewSchema(BaseModel):
    """ Define como um livro será retornado: livro + bookmarks.
    """
    id: int
    titulo: str
    autoria: str
    editora: Optional[str] = None
    ano: Optional[int] = None
    total_bookmarks: int
    bookmarks: List[BookmarkSchema]


class LivroDelSchema(BaseModel):
    """ Define como deve ser a estrutura do dado retornado após uma requisição de remoção de livro. """
    message: str
    titulo: str

def apresenta_livro(livro: Livro):
    """ Retorna uma representação do livro seguindo o schema definido em LivroViewSchema. """
    return {
        "id": livro.id,
        "titulo": livro.titulo,
        "autoria": livro.autoria,
        "editora": livro.editora,
        "ano": livro.ano,
        "total_bookmarks": len(livro.bookmarks),
        "bookmarks": [
            {
                "id": b.id,
                "pagina": b.pagina,
                "texto": b.texto
            } for b in livro.bookmarks
        ]
    }



