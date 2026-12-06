from sqlalchemy import create_engine, Column, Integer, Float, String
from sqlalchemy.orm import declarative_base, sessionmaker
import pandas as pd
import nh3
import os

Base = declarative_base()
engine = create_engine("sqlite:///igs_data.db")


class CensusTract(Base):
    __tablename__ = "census_tracts"

    id = Column(Integer, primary_key=True)
    census_tract = Column(String, unique=True)
    inclusion_score = Column(Float)
    growth_score = Column(Float)
    economy_score = Column(Float)
    community_score = Column(Float)


Base.metadata.create_all(engine)


def init_db(filename="igs_data.csv"):
    df = pd.read_csv(filename, dtype={"census_tract": str})

    with sessionmaker(bind=engine)() as session:
        existing_tracts = {
            row.census_tract
            for row in session.query(CensusTract.census_tract).all()
        }

        for _, row in df.iterrows():
            tract_id = nh3.clean(str(row["census_tract"]))

            if tract_id not in existing_tracts:
                tract = CensusTract(
                    census_tract=tract_id,
                    inclusion_score=row["inclusion_score"],
                    growth_score=row["growth_score"],
                    economy_score=row["economy_score"],
                    community_score=row["community_score"]
                )

                session.add(tract)
                existing_tracts.add(tract_id)

        session.commit()


def get_db():
    db = sessionmaker(bind=engine)()

    try:
        yield db
    finally:
        db.close()


init_db()

if os.path.exists("igs_data_extra.csv"):
    init_db("igs_data_extra.csv")


if __name__ == "__main__":
    with sessionmaker(bind=engine)() as session:
        tracts = session.query(CensusTract).all()

        for tract in tracts:
            print(tract.census_tract)

        print("Total census tracts:", len(tracts))
        print("Database created successfully!")