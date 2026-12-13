from src.db.psr_database import Base, engine
import src.db.tables

Base.metadata.create_all(engine)
print("Tables created")