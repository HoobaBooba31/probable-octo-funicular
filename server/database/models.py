from sqlalchemy.ext.declarative import declarative_base 
from sqlalchemy.dialects.postgresql import JSON
from sqlalchemy import Column, Integer, String, Boolean


Base = declarative_base()


class AIModel(Base):
    
    __tablename__ = 'ai_models'

    id = Column(Integer, primary_key=True, index=True)
    model = Column(String, index=True, unique=True)  # e.g., 'gpt-4', 'DALL-E'
    API_key = Column(String, unique=True, index=True)
    URL_send = Column(String, index=True, unique=True)
    model_name = Column(String, index=True, unique=True) # e.g., 'gpt-4.1', 'GigaChat-2-Max' for requests
    tokens = Column(Integer, default=0)
    max_tokens = Column(Integer, default=4096)  # Maximum tokens allowed per request
    type_of_model = Column(String)  # e.g., 'text' or 'image'
    additional_payload = Column(JSON, default={})  # JSON string for any additional parameters
    additional_params = Column(JSON, default={})  # JSON string for any additional parameters
    is_free_usage = Column(Boolean, default=False)  # Indicates if the model has free usage


class User(Base):

    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(Integer, unique=True, index=True)
    is_admin = Column(Boolean, default=False)
    text_usage = Column(Integer, default=0)
    image_usage = Column(Integer, default=0)
    text_quota = Column(Integer, default=0) # count of usage in text
    image_quota = Column(Integer, default=0)
    free_usage = Column(Integer, default=10)  # Free usage limit for weak models 
