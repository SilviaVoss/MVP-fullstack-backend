from pydantic import BaseModel

class BookmarkSchema(BaseModel):
    """ Define como um bookmark deve ser representado (inserção ou exibição) """
    texto: str
    pagina: int
    livro_id: int


class BookmarkBuscaSchema(BaseModel):
    """ Define como deve ser a estrutura para buscar um bookmark por ID. """
    id: int


class BookmarkDelSchema(BaseModel):
    """ Define como deve ser a estrutura do dado retornado após remoção de bookmark. """
    message: str
    id: int
