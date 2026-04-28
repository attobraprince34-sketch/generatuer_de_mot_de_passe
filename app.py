import secrets
import string

# generateur de mot de passe securisé

def generer_mot_de_passe(longeur):
    alphabet = string.ascii_letters + string.digits + string.punctuation

    mot_de_passe = "".join(secrets.choice(alphabet) for i in range(longeur))
    return mot_de_passe

while True:
    longeur = int(input("veillez entrer une longeur\n \n"))
    print(f"votre mot de passe est : {generer_mot_de_passe(longeur)}")