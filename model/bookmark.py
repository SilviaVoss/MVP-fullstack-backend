
from sqlalchemy import Column, String, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from typing import Union
from model.base import Base


class Bookmark(Base):
    __tablename__ = 'bookmark'

    id = Column(Integer, primary_key=True, autoincrement=True)
    texto = Column(String(4000))
    pagina = Column(Integer)
    data_insercao = Column(DateTime, default=datetime.now())

    # Definição do relacionamento entre o livro e um bookmark.
    # Aqui está sendo definido a coluna 'livro' que vai guardar
    # a referencia ao livro, a chave estrangeira que relaciona
    # um livro ao bookmark.
    livro = Column(Integer, ForeignKey("livro.id"), nullable=False)
    livro_rel = relationship("Livro", back_populates="bookmarks")

    def __init__(self, texto:str, pagina:int, data_insercao:Union[DateTime, None] = None):
        """
        Cria um Comentário

        Arguments:
            texto: o texto de um comentário.
            pagina: número da página do comentário.
            data_insercao: data de quando o comentário foi feito ou inserido
                           à base
        """
        self.texto = texto
        self.pagina = pagina
