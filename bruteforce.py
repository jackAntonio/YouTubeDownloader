import itertools
import string
import time


def brute_force_password():
    password = input("Mot de passe :")

    # Définir tous les caractères possibles
    chars = string.ascii_letters + string.digits + string.punctuation

    # Ajuster la plage de longueur à 4-16 caractères
    min_length = 4
    max_length = 16

    print(f"\nBrute-force en cours sur les mots de passe de {min_length} à {max_length} caractères...")
    print("Caractères testés :", chars)
    print()

    start_time = time.time()
    attempts = 0

    # Boucle sur les longueurs de 4 à 16
    for length in range(min_length, max_length + 1):
        print(f"Test des mots de passe de {length} caractères...")

        # Générer toutes les combinaisons possibles pour cette longueur
        for attempt in itertools.product(chars, repeat=length):
            attempts += 1
            attempt_str = ''.join(attempt)

            # Afficher la progression tous les 100000 tentatives
            if attempts % 100000 == 0:
                print(f"Tentative #{attempts}: {attempt_str}")

            # Vérifier si le mot de passe est trouvé
            if attempt_str == password:
                end_time = time.time()
                duration = end_time - start_time
                print(f"\nMot de passe trouvé : {attempt_str}")
                print(f"Trouvé en {attempts} tentatives et {duration:.2f} secondes")
                return

    print("Mot de passe non trouvé dans la plage spécifiée.")


# Exécuter la fonction
if __name__ == "__main__":
    brute_force_password()