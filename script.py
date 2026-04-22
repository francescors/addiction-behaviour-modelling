import numpy as np
import matplotlib.pyplot as plt
import math

def modele(p, N, q=0.8, d=0.2, E0=1, C0=0, Rmax=7, Smax=0.5, lamb0=0.2, m_e=0.01, m_lambda=0.001):
    b = 2 * d / q
    k = p / q * Smax
    h = p * Smax
    S0 = Smax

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
    
    taux = 0

    for i in range(N):
        lamb = lamb + m_lambda
        phi[i] = C[i] - S[i] - E[i]
        V[i] = max(0, min(phi[i], 1))
        A[i] = q * V[i] + np.random.poisson(lamb, size=1) / Rmax * q * (1 - V[i])
        C[i + 1] = (1 - d) * C[i] + b * min(1, 1 - C[i]) * A[i]
        S[i + 1] = S[i] + p * max(0, Smax - S[i]) - h * C[i] - k * A[i]
        E[i + 1] = E[i] - m_e
        
        taux += 1

    return V, A, C, S, E, taux

# CONDITIONS INITIALES
N = 200
t = np.linspace(0, N, N + 1)  # Ajusté pour correspondre à la dimension de la sortie
p = 0.8  # valeur entre 0,2-0,8

# Appel de la fonction modele une seule fois
V, A, C, S, E, taux = modele(0.3, N=N, C0=1, Smax=0.1, E0=0.3)

# PLOT
plt.plot(t, V, label='V :  Niveau de vulnérabilité')
plt.plot(t, A, label='A :  Addiction exercée')
plt.plot(t, C, label='C : Intensité de désir')
plt.plot(t, S, label='S : Intensité de self-control')
plt.plot(t, E, label='E : Influence sociétale')
plt.axhline(y=0.85, color='r', linestyle='--', label='seuil de vulnérabilité')
plt.xlabel('Temps en semaines')
plt.ylabel('Valeurs')
plt.title('Évolution des valeurs au fil du temps')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
#plt.text(1.1, 0, f'p={p}, d=0.2, q=0.8', transform=plt.gca().transAxes)
plt.grid(True)
plt.show()
