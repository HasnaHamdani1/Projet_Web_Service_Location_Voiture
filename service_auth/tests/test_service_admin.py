"""Un seul administrateur pour toute l'application : son jeton et /auth/me ne portent aucun périmètre de service."""
import os

import jwt
from fastapi.testclient import TestClient

os.environ["DATABASE_URL"] = "sqlite:///./test_auth.db"
os.environ["JWT_SECRET"] = SECRET = "secret-de-test-service-auth-0123456789"

from service_auth.database import Base, SessionLocal, engine  # noqa: E402
from service_auth.main import app  # noqa: E402
from service_auth.models import Administrateur, Client, Utilisateur  # noqa: E402
from service_auth.security import hash_password  # noqa: E402

MDP = "MotDePasseTest2026"


def setup_module():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    with SessionLocal() as db:
        db.add(Utilisateur(id=1, nom="Admin", email="admin@test.ma", mot_de_passe=hash_password(MDP), role="ADMINISTRATEUR"))
        db.flush()
        db.add(Administrateur(id=1))
        db.add(Utilisateur(id=2, nom="Client", email="client@test.ma", mot_de_passe=hash_password(MDP), role="CLIENT"))
        db.flush()
        db.add(Client(id=2, adresse="Agadir"))
        db.commit()


def teardown_module():
    engine.dispose()
    os.remove("test_auth.db")


def test_admin_unique_sans_service():
    client = TestClient(app)
    r = client.post("/auth/token", json={"email": "admin@test.ma", "mot_de_passe": MDP})
    assert r.status_code == 200, r.text
    token = r.json()["access_token"]
    claims = jwt.decode(token, SECRET, algorithms=["HS256"])
    assert claims["role"] == "ADMINISTRATEUR" and "service" not in claims
    profil = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"}).json()
    assert profil["role"] == "ADMINISTRATEUR" and profil["service"] is None


def test_client_sans_service():
    client = TestClient(app)
    token = client.post("/auth/token", json={"email": "client@test.ma", "mot_de_passe": MDP}).json()["access_token"]
    assert "service" not in jwt.decode(token, SECRET, algorithms=["HS256"])
    assert client.get("/auth/me", headers={"Authorization": f"Bearer {token}"}).json()["service"] is None
