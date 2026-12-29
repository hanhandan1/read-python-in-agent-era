from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column
class Base(DeclarativeBase):
    pass
class Note(Base):
    __tablename__ = "notes"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column()
engine = create_engine("sqlite://")
Base.metadata.create_all(engine)
with Session(engine) as writer:
    writer.add_all([Note(id=2, title="contents"), Note(id=3, title="function")])
    writer.commit()
query = select(Note).where(Note.id >= 3).order_by(Note.id)
with Session(engine) as reader:
    notes = reader.scalars(query).all()
    print([(note.id, note.title) for note in notes])
engine.dispose()
