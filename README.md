# Modélisation du comportement addictif

Simulation mathématique de la dynamique de l'addiction à une substance,  
développée dans le cadre du projet fin MAM3 à Polytech Nice-Sophia (avril 2024).

## Description

Le modèle simule l'évolution hebdomadaire de 5 variables pour 1 ou 2 patients :

- `C(t)` — intensité du désir pour la substance
- `S(t)` — intensité du self-control
- `E(t)` — influence extérieure (sociale, économique, légale)
- `V(t)` — vulnérabilité (état addictif si V ≥ 0.85)
- `A(t)` — fréquence de consommation (loi de Poisson)

## Études réalisées

- Influence du paramètre d'environnement `mE`
- Influence de la thérapie de renforcement cognitif `p`
- Influence de l'exposition aux occasions sociales `λ`
- Scénarios : individu sain devenu addicte, guérison, consommation occasionnelle
- Modèle à 2 patients avec interaction sociale

## Lancement

```bash
python script.py       # 1 patient, exploration des paramètres
python gang.py         # 3 scénarios comparatifs
python 2PATIENTS.py    # modèle à 2 patients en interaction
```

## Technologies

- Python 3
- NumPy
- Matplotlib

## Auteurs

Lucile JAM, Camilia HAGHIGHI, Francesco ORSI
