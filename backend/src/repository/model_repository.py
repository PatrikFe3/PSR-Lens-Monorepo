from sqlalchemy import select
from sqlalchemy.orm import Session

class ModelRepository:
    def __init__(self, session: Session):
        self.session = session

