from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
class Client(Base):
    __tablename__ = "clients"
    id = Column(Integer, primary_key=True, index = True)
    name = Column(String, index=True)
    industry = Column(String)
    email = Column(String, unique = True, index= True)
class Material(Base):
    __tablename__ = "materials"
    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String, unique=True, index=True)
    name = Column(String)
    base_price = Column(Float)
    variants = relationship("PricingVariant", back_populates="material")
class PricingVariant(Base):
    __tablename__ = "pricing_variants"
    id = Column(Integer, primary_key=True, index=True)
    material_id = Column(Integer, ForeignKey("materials.id"))
    tier_name = Column(String)
    multiplier = Column(Float)
    material = relationship("Material", back_populates="variants")