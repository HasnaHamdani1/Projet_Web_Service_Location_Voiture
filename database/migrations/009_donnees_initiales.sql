-- Données initiales : la plateforme n'est pas vide au premier lancement (base neuve).
-- - L'administrateur unique de l'application (id 1) : admin@parcauto.ma / ParcAuto@2026
--   (à personnaliser avec : docker compose exec service_auth python -m service_auth.create_admin)
-- - 6 véhicules disponibles, avec leurs photos (copiées dans /app/uploads par Dockerfile.vehicule).
-- Exécuté seulement sur une base vide (docker-entrypoint-initdb.d), après 001 à 008.

-- Fichier en UTF-8 : sans cette ligne, « Série » est enregistré « SÃ©rie »
SET NAMES utf8mb4;

INSERT INTO utilisateurs (id, nom, email, motDePasse, telephone, role) VALUES
  (1, 'Administrateur PARC AUTO', 'admin@parcauto.ma', 'scrypt$16384$8$1$qbgkwLws_J-L2zumqK6pNA$s1wtU96-sm5bCdHys8zcKCRaWLk7nkJhxmQCXMMGnKnv0M3YOf-ldV8WdsfMqlrPA7zM1Iru4cS--7GMDfwcZQ', NULL, 'ADMINISTRATEUR');
INSERT INTO administrateurs (id) VALUES (1);

INSERT INTO vehicules (immatriculation, marque, modele, annee, prixParJour, statut, image_url, administrateur_id) VALUES
  ('12345-A-1', 'Volkswagen', 'Touareg', 2024, 950.00, 'DISPONIBLE', '/uploads/veh1.jpg', 1),
  ('23456-B-1', 'Audi', 'A3 Sportback', 2023, 650.00, 'DISPONIBLE', '/uploads/veh3.jpg', 1),
  ('34567-A-6', 'Volkswagen', 'Golf 8 GTI', 2023, 700.00, 'DISPONIBLE', '/uploads/veh4.jpg', 1),
  ('45678-D-1', 'BMW', 'Série 3', 2022, 800.00, 'DISPONIBLE', '/uploads/veh5.jpg', 1),
  ('56789-A-1', 'Land Rover', 'Range Rover Sport', 2024, 1500.00, 'DISPONIBLE', '/uploads/veh6.jpg', 1),
  ('67890-H-1', 'Land Rover', 'Range Rover Velar', 2023, 1300.00, 'DISPONIBLE', '/uploads/veh7.jpg', 1);
