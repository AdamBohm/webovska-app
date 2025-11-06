import pytest
from app import app, db
from models import User, Item


@pytest.fixture
def client(monkeypatch):
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    client = app.test_client()

    # Ensure a clean DB
    with app.app_context():
        db.drop_all()
        db.create_all()

    yield client

    # teardown
    with app.app_context():
        db.session.remove()
        db.drop_all()


def test_register_login_add_delete(client):
    # register
    rv = client.post('/register', data={'email': 't@t.com', 'password': 'secret', 'password2': 'secret'})
    assert rv.status_code in (302, 200)

    # login
    rv = client.post('/login', data={'email': 't@t.com', 'password': 'secret'}, follow_redirects=True)
    assert 'Přihlásit' not in rv.get_data(as_text=True)

    # add item
    rv = client.post('/add', data={'name': 'test item', 'description': 'desc'}, follow_redirects=True)
    assert b'test item' in rv.data

    # get item id
    with app.app_context():
        item = Item.query.filter_by(name='test item').first()
        assert item is not None
        item_id = item.id

    # delete item
    rv = client.post(f'/delete/{item_id}', follow_redirects=True)
    assert b'test item' not in rv.data
