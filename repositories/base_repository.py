from sqlalchemy.orm import Session

class BaseRepository:
    def __init__(self, model, session: Session):
        self.model = model
        self.session = session

    def get(self, id: int):
        return self.session.get(self.model, id)

    def get_all(self):
        return self.session.query(self.model).all()

    def create(self, **kwargs):
        obj = self.model(**kwargs)
        self.session.add(obj)
        self.session.commit()
        self.session.refresh(obj)
        return obj

    def update(self, obj, **kwargs):
        for key, value in kwargs.items():
            setattr(obj, key, value)
        self.session.commit()
        self.session.refresh(obj)
        return obj

    def delete(self, obj):
        self.session.delete(obj)
        self.session.commit()