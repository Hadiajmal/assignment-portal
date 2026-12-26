import pytest
from app import app, load_submissions

@pytest.fixture
def client(tmp_path):
    # every test gets its own empty data folder, never the real one
    app.config["TESTING"] = True
    app.config["DATA_DIR"] = str(tmp_path)
    with app.test_client() as c:
        yield c

GOOD = {
    "name": "Hadia Ajmal",
    "reg_no": "FA23-BSE-046",
    "title": "DevOps Lab",
    "url": "https://github.com/hadia/repo",
}

def test_valid_submission_saved(client):
    r = client.post("/", data=GOOD, follow_redirects=True)
    assert b"FA23-BSE-046" in r.data
    assert len(load_submissions()) == 1

def test_missing_reg_no_rejected(client):
    r = client.post("/", data={**GOOD, "reg_no": ""})
    assert b"Missing registration number" in r.data
    assert len(load_submissions()) == 0

def test_invalid_url_rejected(client):
    r = client.post("/", data={**GOOD, "url": "not-a-url"})
    assert b"Invalid submission URL" in r.data
    assert len(load_submissions()) == 0
