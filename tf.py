import itertools
import string
import time
from multiprocessing import Pool, cpu_count
import hashlib


def brute_force_chunk(args):
    """Fonction pour tester un chunk de combinaisons"""
    chars, length, target_hash, algorithm = args
    hash_function = getattr(hashlib, algorithm)

    for attempt in itertools.product(chars, repeat=length):
        attempt_str = ''.join(attempt)
        attempt_hash = hash_function(attempt_str.encode()).hexdigest()

        if attempt_hash == target_hash:
            return attempt_str
    return None


def optimized_brute_force():
    password = input("Mot de passe :")

    # Ensemble de caractères optimisé (ordonnés par fréquence d'utilisation)
    chars = (string.ascii_lowercase +
             string.ascii_uppercase +
             string.digits +
             string.punctuation)

    # Plage de longueur
    min_length = 4
    max_length = 16

    print(f"Optimisation du brute-force ({min_length}-{max_length} caractères)...")
    start_time = time.time()

    # Utiliser plusieurs processeurs
    num_processes = cpu_count()
    print(f"Utilisation de {num_processes} cœurs CPU")

    # Créer un pool de processus
    with Pool(processes=num_processes) as pool:
        # Générer les arguments pour chaque longueur
        for length in range(min_length, max_length + 1):
            print(f"Test des mots de passe de {length} caractères...")

            # Diviser le travail en chunks
            # Pour les longueurs plus grandes, diviser en sous-ensembles
            if length > 6:  # Pour les longueurs grandes, diviser le travail
                # Créer des chunks basés sur le premier caractère
                chunks = []
                for first_char in chars[:min(20, len(chars))]:  # Limiter pour ne pas surcharger
                    args = (chars, length - 1, hashlib.md5(password.encode()).hexdigest(), 'md5')
                    chunks.append(args)

                # Si le mot de passe commence par un des caractères testés
                result = pool.map(brute_force_chunk, chunks)
                for res in result:
                    if res:
                        print(f"Mot de passe trouvé : {res}")
                        return
            else:
                # Pour les longueurs petites, tester directement
                for attempt in itertools.product(chars, repeat=length):
                    attempt_str = ''.join(attempt)

                    if attempt_str == password:
                        end_time = time.time()
                        print(f"Mot de passe trouvé : {attempt_str}")
                        print(f"Temps écoulé : {end_time - start_time:.2f} secondes")
                        return

    print("Mot de passe non trouvé.")


# Méthode encore plus rapide avec wordlist
def hybrid_approach():
    password = input("Mot de passe :")

    # 1. Dictionnaire de mots de passe courants
    common_passwords = [
        'password', '123456', '123456789', 'qwerty', 'abc123', 'password123',
        'admin', 'root', 'welcome', 'user', 'login', 'administrator'
    ]

    chars = string.ascii_letters + string.digits + "@#$%"
    print("Début du test hybride...")
    start_time = time.time()

    # 2. Tester d'abord les mots de passe courants
    print("Test des mots de passe courants...")
    for pwd in common_passwords:
        if pwd == password:
            print(f"Mot de passe trouvé par dictionnaire : {pwd}")
            return

    # 3. Brute-force optimisé (longueur 4-6 uniquement pour la démo)
    for length in range(4, 7):
        print(f"Brute-force des mots de passe de {length} caractères...")
        for attempt in itertools.product(chars, repeat=length):
            attempt_str = ''.join(attempt)
            if attempt_str == password:
                end_time = time.time()
                print(f"Mot de passe trouvé : {attempt_str}")
                print(f"Temps écoulé : {end_time - start_time:.2f} secondes")
                return


# Utilisation de Rainbow Tables (simulation)
def rainbow_table_approach():
    """Simulation d'une approche par tables arc-en-ciel"""
    password = input("Mot de passe (max 6 caractères pour la démo) :")

    # Pour les vraies tables arc-en-ciel, vous utiliseriez une base de données pré-calculée
    # Ici c'est une simulation pour démontrer le concept
    print("Recherche dans les tables arc-en-ciel...")

    # Créer une "mini table" pour les mots de passe courts
    chars = string.ascii_lowercase + string.digits
    rainbow_table = {}

    print("Génération de la table arc-en-ciel...")
    for length in range(4, 7):
        count = 0
        for attempt in itertools.product(chars, repeat=length):
            attempt_str = ''.join(attempt)
            hash_value = hashlib.md5(attempt_str.encode()).hexdigest()
            rainbow_table[hash_value] = attempt_str
            count += 1
            if count > 100000:  # Limite pour la démo
                break


    target_hash = hashlib.md5(password.encode()).hexdigest()

    if target_hash in rainbow_table:
        print(f"Mot de passe trouvé par table arc-en-ciel : {rainbow_table[target_hash]}")
    else:
        print("Non trouvé dans la table.")


if __name__ == "__main__":
    print("Choisissez une méthode :")
    print("1. Brute-force optimisé")
    print("2. Approche hybride (dictionnaire + brute-force)")
    print("3. Tables arc-en-ciel")

    choice = input("Votre choix : ")

    if choice == "1":
        optimized_brute_force()
    elif choice == "2":
        hybrid_approach()
    elif choice == "3":
        rainbow_table_approach()
    else:
        print("Choix invalide")