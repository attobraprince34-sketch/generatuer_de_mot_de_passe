# Générateur de mot de passe sécurisé

Ce petit script Python crée un mot de passe aléatoire et sécurisé en utilisant le module `secrets`.

## Description

Le script `app.py` demande à l'utilisateur de saisir une longueur, puis génère un mot de passe composé :
- de lettres majuscules et minuscules
- de chiffres
- de caractères de ponctuation

## Prérequis

- Python 3.x
- Aucun package externe requis (utilise uniquement la bibliothèque standard)

## Utilisation

1. Ouvrir un terminal dans le dossier du projet.
2. Lancer le script avec :

```bash
python app.py
```

3. Saisir la longueur souhaitée du mot de passe lorsqu'on vous le demande.
4. Le script affiche ensuite le mot de passe généré.

## Exemple

```text
veillez entrer une longeur
 
12
votre mot de passe est : Q$7fA9_pL!s2
```

## Remarques

- Le mot de passe généré est aléatoire et ne doit pas être prévisible.
- Veillez à choisir une longueur suffisante pour garantir une meilleure sécurité.
