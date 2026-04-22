import numpy as np
import matplotlib.pyplot as plt

# Variable d'état

# C: intensité de désir pour la substance addictante
# S: intensité de self control
# E: intensité de l'influence extérieur : sociale, économique, légal
# V: vulnerabilité
# A: frequence de consommation

# constantes
# d: effet
# q: quantité maximale physiologique (ce que le corps de l'individu est capable d'ingérer)
# p: resilience psychologique
# h: coefficient de la compétition directe entre S et C
# k: coefficient de la résultante de S de la consommation 
# b: influence du passage à l'acte


def modele(t, p, q=0.8, d=0.2, E0=0, C0=0.5, Rmax=7, S0=0.3, Smax=1, lamb0=0.2, N=300, m_e=0, m_lambda=0.0):
    b = 2 * d / q
    k = p / q * Smax
    h = p * Smax
    
    if (S0==""):
        S0=Smax

    lamb = lamb0

    C = np.zeros(N + 1)
    S = np.zeros(N + 1)
    E = np.zeros(N + 1)
    V = np.zeros(N + 1)
    A = np.zeros(N + 1)
    phi = np.zeros(N + 1)

    C[0] = C0
    S[0] = S0
    E[0] = E0

#me positif et E decroit selon la vitesse ca se degrade plus ou moins vite

    R = np.random.poisson(lamb, size=N)

    for i in range(N):
        #lamb = lamb + m_lambda
        phi[i] = C[i] - S[i] - E[i]
        V[i] = max(0, min(phi[i], 1))
        A[i] = q * V[i] + R[i] / Rmax * q * (1 - V[i])
        C[i + 1] = (1 - d) * C[i] + b * min(1, 1 - C[i]) * A[i]
        S[i + 1] = S[i] + p * max(0, Smax - S[i]) - h * C[i] - k * A[i]
        if (t[i]>100):
            E[i + 1]=E[i]
        else: 
            E[i + 1] = E[i] - m_e
    return V, A, C, S, E

# essayer de changer E
#test

# # CONDITIONS INITIALES
N = 300
t = np.linspace(0, N, N + 1)  
p = 0.2
# smax valzur max qu'il peut atteindre'
V, A, C, S, E = modele(t, p)
#q=0.8
# PLOT

plt.subplot(3, 1, 1)
plt.plot(t, V, label='V :  Niveau de vulnérabilité')
plt.plot(t, A, label='A :  Addiction exercée')
plt.plot(t, C, label='C : Intensité de désir')
plt.plot(t, S, label='S : Intensité de self-control')
plt.plot(t, E, label='E : Influence sociétale')
plt.axhline(y=0.85, color='r', linestyle='--', label='seuil de vulnérabilité')
plt.xlabel('Temps')
plt.ylabel('Valeurs')
plt.title('Évolution des valeurs au fil du temps pour un individu sain devenu addicte')
plt.grid(True)

# CONDITIONS INITIALES
N = 300
t = np.linspace(0, N, N + 1)  
p = 0.4
V, A, C, S, E = modele(t, p)
# PLOT
plt.subplot(3, 1, 2)
plt.plot(t, V, label='V :  Niveau de vulnérabilité')
plt.plot(t, A, label='A :  Addiction exercée')
plt.plot(t, C, label='C : Intensité de désir')
plt.plot(t, S, label='S : Intensité de self-control')
plt.plot(t, E, label='E : Influence sociétale')
plt.axhline(y=0.85, color='r', linestyle='--', label='seuil de vulnérabilité')
plt.xlabel('Temps')
plt.ylabel('Valeurs')
plt.title('Évolution des valeurs au fil du temps pour un individu addicte devenu sain')
plt.grid(True)

# CONDITIONS INITIALES
N = 300
t = np.linspace(0, N, N + 1)  
p = 0.8
V, A, C, S, E = modele(t,p,)
#q=0.8
# PLOT
plt.subplot(3, 1, 3)
plt.plot(t, V, label='V :  Niveau de vulnérabilité')
plt.plot(t, A, label='A :  Addiction exercée')
plt.plot(t, C, label='C : Intensité de désir')
plt.plot(t, S, label='S : Intensité de self-control')
plt.plot(t, E, label='E : Influence sociétale')
plt.axhline(y=0.85, color='r', linestyle='--', label='seuil de vulnérabilité')
plt.xlabel('Temps')
plt.ylabel('Valeurs')
plt.title('Évolution des valeurs au fil du temps pour un individu qui consomme en soirée')
plt.legend(bbox_to_anchor=(2.5, 1), loc='upper left')
plt.legend()
plt.grid(True)

plt.show()

