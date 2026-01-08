from sqlalchemy import String, ForeignKey, Integer, Column
import typing
from sqlalchemy.orm import DeclarativeBase, relationship, Mapped

class Base(DeclarativeBase):
    pass

class Topic(Base):
    __tablename__ = 'topic'
    id = Column(Integer, primary_key=True)
    name = Column(String)

class Message(Base):
    __tablename__ = 'message'
    id = Column(Integer,  primary_key=True)
    content = Column(String)
    topic_id = Column(ForeignKey("topic.id"))

