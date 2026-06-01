from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models
import schemas
models.Base.metadata.create_all(bind=engine)
app = FastAPI(title="SmartQUote API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
@app.get("/")
def health_check():
    return {"status": "API is secure and active"}
@app.post("/calculate")
def calculate_quote(request: schemas.QuoteRequest, db: Session = Depends(get_db)):
    
    material = db.query(models.Material).filter(models.Material.sku == request.material_sku).first()
    
    if not material:
        raise HTTPException(status_code=404, detail="Material SKU not found in database.")

    base_cost = material.base_price * request.quantity
    final_cost = base_cost
    applied_multiplier = 1.0

    if request.tier_name:
        variant = db.query(models.PricingVariant).filter(
            models.PricingVariant.material_id == material.id,
            models.PricingVariant.tier_name == request.tier_name
        ).first()
        
        if variant:
            applied_multiplier = variant.multiplier
            final_cost = base_cost * applied_multiplier

    return {
        "client_id": request.client_id,
        "sku": material.sku,
        "quantity": request.quantity,
        "base_cost": round(float(base_cost or 0.0), 2),  # type: ignore
        "discount_tier": request.tier_name,
        "applied_multiplier": applied_multiplier,
        "final_quote_price": round(float(final_cost or 0.0), 2)  # type: ignore
    }