from sqlalchemy import select
from sqlalchemy.orm import Session

class ModelRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, id: int):
        pass

    def get_by_category(self, category_id: int):
        pass

    def add(self):
        pass