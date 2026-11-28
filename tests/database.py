from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from app.main import app
from app.database import Base, get_db
from app.config import settings
from sqlalchemy.orm import sessionmaker
import pytest


url= f"postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}/fastapi_test"
engine = create_engine(url=url)
TestingSession_local = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base.metadata.create_all(bind=engine)

''' scope="module" means this fixture will be created once per test module and shared among all tests in that module.i.e, 
fixture function wii run once at the beginning of the test module and the same fixture instance will be used for all tests in that module. '''
# @pytest.fixture(scope="module")
@pytest.fixture(scope="function")
def session():
    ''' crate a new database session for a test and after the test is completed drop all the tables
      and create new tables for next test'''
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSession_local()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture(scope="function")
def client(session):
    ''' this fixture will create a new database session for each test and override the get_db dependency to use this session.
    This way, each test will have its own isolated database session and will not interfere with other tests.'''
    def override_get_db():
        db=TestingSession_local()
        try:
            yield db
        finally:
            db.close()
    
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)