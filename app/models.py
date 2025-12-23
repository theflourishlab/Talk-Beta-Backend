from sqlalchemy import Column, Integer, String, Date, Text
from .database import Base

class DailyPrompt(Base):
    __tablename__ = "daily_prompts"

    date = Column(Date, primary_key=True, index=True)
    prompt_text = Column(Text, nullable=False)
    image_url = Column(String, nullable=True) # URL or base64

class DailyClarity(Base):
    __tablename__ = "daily_clarity"

    date = Column(Date, primary_key=True, index=True)
    clarity_text = Column(Text, nullable=False)

class DailyExpansion(Base):
    __tablename__ = "daily_expansion"

    date = Column(Date, primary_key=True, index=True)
    expansion_text = Column(Text, nullable=False)
