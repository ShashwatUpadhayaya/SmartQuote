from database import SessionLocal
from models import Client, Material, PricingVariant

db = SessionLocal()

print("Starting database seed...")

new_client = Client(name="Acme Corp", industry="Construction", email="test@acme.com")
db.add(new_client)

new_material = Material(sku="STEEL-001", name="Industrial Steel Beam", base_price=125.50)
db.add(new_material)

db.commit()

new_variant = PricingVariant(material_id=new_material.id, tier_name="Bulk Discount", multiplier=0.9)
db.add(new_variant)

db.commit()
db.close()

print("Added STEEL-001 to the database!")