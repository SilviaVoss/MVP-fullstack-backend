from model.base import Base
from sqlalchemy import Column, String, Integer, DateTime, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from typing import Union

from    model.bookmark import Bookmark


class Livro(Base):
    __tablename__ = 'livro'
    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String, nullable=False)
    autoria = Column(String, nullable=False)
    editora = Column(String)
    ano = Column(Integer)
    data_insercao = Column(DateTime, default=datetime.now())

    # Definição do relacionamento entre o livro e o comentário.
    # Essa relação é implicita, não está salva na tabela 'livro',
    # mas aqui estou deixando para SQLAlchemy a responsabilidade
    # de reconstruir esse relacionamento.
    # cascade="all, delete-orphan" garante que ao deletar o livro,
    # todos os bookmarks relacionados também sejam deletados
    bookmarks = relationship("Bookmark", back_populates="livro_rel", cascade="all, delete-orphan")

    def __init__(self, titulo:str, autoria:str, editora:str, ano:int):
        """
        Cadastra um livro

        Arguments:
            id: primary key gerada automaticamente com incremento para cada livro criado.
            titulo: título do livro.
            autoria: autor do livro.
            editora: editora do livro.
            ano: ano de publicação do livro.
            data_insercao: data de quando o livro foi inserido à base
        """
        self.titulo = titulo
        self.autoria = autoria
        self.editora = editora
        self.ano = ano
    
    def adiciona_bookmark(self, bookmark:Bookmark):
        """ Adiciona um novo bookmark ao Livro
        """
        self.bookmarks.append(bookmark)

