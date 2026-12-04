import pytest
from src.support_mas.db_init import init_dbs

@pytest.fixture(autouse=True)
def setup_db():
    init_dbs()