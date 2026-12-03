from getpass import getpass

from sqlalchemy.exc import IntegrityError

from .database import SessionLocal
from .models import Administrateur, Utilisateur
from .security import hash_password

# Un seul administrateur pour toute l'application : il gère tous les services
# (Véhicules, Réservations, Contrats, Retours).


def main():
    db = SessionLocal()
    try:
        if db.query(Administrateur).first() is not None:
            raise SystemExit("Un administrateur existe déjà : l'application n'en accepte qu'un seul.")

        nom = input("Nom de l'administrateur: ").strip()
        email = input("E-mail: ").strip().casefold()
        password = getpass("Mot de passe (12 caractères minimum): ")
        confirmation = getpass("Confirmer le mot de passe: ")

        if not nom or "@" not in email or len(password) < 12 or password != confirmation:
            raise SystemExit("Mot de passe invalide ou confirmation différente.")

        user = Utilisateur(
            nom=nom,
            email=email,
            mot_de_passe=hash_password(password),
            role="ADMINISTRATEUR",
        )
        db.add(user)
        db.flush()

        db.add(Administrateur(id=user.id))
        db.commit()

        print(f"Administrateur créé: {email} (gère tous les services)")

    except IntegrityError as exc:
        db.rollback()
        raise SystemExit("Cet e-mail existe déjà.") from exc

    finally:
        db.close()


if __name__ == "__main__":
    main()
