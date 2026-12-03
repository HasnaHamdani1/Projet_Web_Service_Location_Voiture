from getpass import getpass

from sqlalchemy.exc import IntegrityError

from .database import SessionLocal
from .models import Administrateur, Utilisateur
from .security import hash_password

# Un seul administrateur pour toute l'application : il gère tous les services
# (Véhicules, Réservations, Contrats, Retours).
# Une base neuve en contient déjà un (009_donnees_initiales.sql : admin@parcauto.ma / ParcAuto@2026) :
# cette commande le personnalise (nom, e-mail, mot de passe) au lieu d'en créer un deuxième.


def main():
    db = SessionLocal()
    try:
        admin = db.query(Administrateur).first()
        existant = db.get(Utilisateur, admin.id) if admin else None
        if existant:
            print(f"Administrateur actuel : {existant.email} (il sera modifié, l'application n'en a qu'un seul)")

        nom = input("Nom de l'administrateur: ").strip()
        email = input("E-mail: ").strip().casefold()
        password = getpass("Mot de passe (12 caractères minimum): ")
        confirmation = getpass("Confirmer le mot de passe: ")

        if not nom or "@" not in email or len(password) < 12 or password != confirmation:
            raise SystemExit("Mot de passe invalide ou confirmation différente.")

        if existant:
            existant.nom = nom
            existant.email = email
            existant.mot_de_passe = hash_password(password)
            db.commit()
            print(f"Administrateur modifié: {email} (gère tous les services)")
            return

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
        raise SystemExit("Cet e-mail est déjà utilisé par un autre compte.") from exc

    finally:
        db.close()


if __name__ == "__main__":
    main()
