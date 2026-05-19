import pytest
from app import create_app, db
from app.models import Expense, User


@pytest.fixture
def app_client():
    app = create_app(
        {
            'TESTING': True,
            'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
        }
    )

    with app.app_context():
        client = app.test_client()
        yield client
        db.session.remove()


def test_home_page(app_client):
    response = app_client.get('/')
    assert response.status_code == 200
    assert 'Controle suas despesas' in response.data.decode('utf-8')


def test_login_required_add_expense(app_client):
    response = app_client.get('/add')
    assert response.status_code == 302
    assert '/login' in response.headers['Location']


def test_register_login_and_add_expense(app_client):
    response = app_client.post(
        '/register',
        data={
            'username': 'tester',
            'password': 'senha123',
            'confirm': 'senha123',
        },
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert 'Bem-vindo, tester' in response.data.decode('utf-8')

    response = app_client.post(
        '/add',
        data={
            'date': '2026-05-19',
            'description': 'Teste de despesa',
            'category': 'Alimentação',
            'amount': '45.50',
        },
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert 'Teste de despesa' in response.data.decode('utf-8')


def test_edit_and_delete_expense(app_client):
    response = app_client.post(
        '/register',
        data={
            'username': 'tester2',
            'password': 'senha123',
            'confirm': 'senha123',
        },
        follow_redirects=True,
    )
    assert response.status_code == 200

    response = app_client.post(
        '/add',
        data={
            'date': '2026-05-19',
            'description': 'Conta de luz',
            'category': 'Serviços',
            'amount': '120.00',
        },
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert 'Conta de luz' in response.data.decode('utf-8')

    with app_client.application.app_context():
        expense = Expense.query.filter_by(description='Conta de luz').first()
        assert expense is not None
        expense_id = expense.id

    response = app_client.post(
        f'/expense/{expense_id}/edit',
        data={
            'date': '2026-05-20',
            'description': 'Conta de energia',
            'category': 'Serviços',
            'amount': '125.00',
        },
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert 'Conta de energia' in response.data.decode('utf-8')

    response = app_client.post(
        f'/expense/{expense_id}/delete',
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert 'Conta de energia' not in response.data.decode('utf-8')
