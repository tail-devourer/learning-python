from sqlalchemy import create_engine, ForeignKey, select
from sqlalchemy.orm import sessionmaker, Mapped, mapped_column, relationship, DeclarativeBase

DB_URL = "postgresql+psycopg://alchemy_example:alchemy_example_password@localhost:5432/alchemy_example"
engine = create_engine(DB_URL)

class Base(DeclarativeBase):
    pass

class Parent(Base):
    __tablename__ = "parent"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]

    children: Mapped[list["Child"]] = relationship(back_populates="parent", passive_deletes=True)

class Child(Base):
    __tablename__ = "child"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]

    parent_id: Mapped[int] = mapped_column(ForeignKey("parent.id", ondelete="CASCADE"))
    parent: Mapped["Parent"] = relationship(back_populates="children")

def main():
    Session = sessionmaker(bind=engine)

    with Session() as session:
        new_parent = Parent(name="alchemist")
        session.add(new_parent)
        session.commit()

        all_parents = session.execute(
            select(Parent)
        ).scalars().all()
        specific_parents = session.execute(
            select(Parent).where(Parent.name == "alchemist")
        ).scalars().all()
        parent = session.execute(
            select(Parent).where(Parent.name == "alchemist")
        ).scalar_one()

        parent.name = "philosopher"
        session.commit()

        session.delete(parent)
        session.commit()

if __name__ == '__main__':
    main()
