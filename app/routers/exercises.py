from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date
from ..database import get_db
from ..models import DailyPrompt, DailyClarity, DailyExpansion
from ..services import gemini_service

router = APIRouter()

@router.get("/daily-expansion")
def get_daily_expansion(db: Session = Depends(get_db)):
    today = date.today()
    
    # Check if expansion text exists for today
    db_expansion = db.query(DailyExpansion).filter(DailyExpansion.date == today).first()
    
    if db_expansion:
        return {"date": today, "text": db_expansion.expansion_text}
    
    # Generate new expansion text
    try:
        expansion_text = gemini_service.generate_daily_expansion_text()
        
        new_expansion = DailyExpansion(
            date=today,
            expansion_text=expansion_text
        )
        db.add(new_expansion)
        db.commit()
        db.refresh(new_expansion)
        
        return {"date": today, "text": new_expansion.expansion_text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/daily-clarity")
def get_daily_clarity(db: Session = Depends(get_db)):
    today = date.today()
    
    # Check if clarity text exists for today
    db_clarity = db.query(DailyClarity).filter(DailyClarity.date == today).first()
    
    if db_clarity:
        return {"date": today, "text": db_clarity.clarity_text}
    
    # Generate new clarity text
    try:
        clarity_text = gemini_service.generate_daily_clarity_text()
        
        new_clarity = DailyClarity(
            date=today,
            clarity_text=clarity_text
        )
        db.add(new_clarity)
        db.commit()
        db.refresh(new_clarity)
        
        return {"date": today, "text": new_clarity.clarity_text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/daily-prompt")
def get_daily_prompt(db: Session = Depends(get_db)):
    today = date.today()
    
    # Check if prompt exists for today
    db_prompt = db.query(DailyPrompt).filter(DailyPrompt.date == today).first()
    
    if db_prompt:
        return {"date": today, "prompt": db_prompt.prompt_text}
    
    # Generate new prompt
    try:
        prompt_text = gemini_service.generate_daily_prompt_text()
        
        # Create new entry (image_url will be null initially or we can generate it now)
        # Let's generate it now to keep them synced, or lazy load.
        # Strategy: Generate both now.
        image_url = gemini_service.generate_daily_image_url(prompt_text)
        
        new_prompt = DailyPrompt(
            date=today,
            prompt_text=prompt_text,
            image_url=image_url
        )
        db.add(new_prompt)
        db.commit()
        db.refresh(new_prompt)
        
        return {"date": today, "prompt": new_prompt.prompt_text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/daily-image")
def get_daily_image(db: Session = Depends(get_db)):
    today = date.today()
    
    # Check if prompt exists (it should if /daily-prompt was called, or we create it)
    db_prompt = db.query(DailyPrompt).filter(DailyPrompt.date == today).first()
    
    if db_prompt and db_prompt.image_url:
        return {"date": today, "image_url": db_prompt.image_url}
        
    # If prompt exists but no image (unlikely with current logic) or no prompt
    if not db_prompt:
        # Trigger generation of both
        # We can redirect to get_daily_prompt logic or duplicate it.
        # For simplicity, let's call the service
        try:
            prompt_text = gemini_service.generate_daily_prompt_text()
            image_url = gemini_service.generate_daily_image_url(prompt_text)
            
            new_prompt = DailyPrompt(
                date=today,
                prompt_text=prompt_text,
                image_url=image_url
            )
            db.add(new_prompt)
            db.commit()
            return {"date": today, "image_url": image_url}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
            
    # If prompt exists but image is missing (repair case)
    if db_prompt and not db_prompt.image_url:
        try:
            image_url = gemini_service.generate_daily_image_url(db_prompt.prompt_text)
            db_prompt.image_url = image_url
            db.commit()
            return {"date": today, "image_url": image_url}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
