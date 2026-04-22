import numpy as np
import matplotlib.pyplot as plt
import math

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


def modele(t, d,q=0.8, E0=0.5, C0=[1,0.5], Rmax=7, S0="", lamb0=0.2, N=300, m_e=0.01, m_lambda=0.001,alpha=1,gamma=10,beta=2):
   b = d
   k = d
   h = d
   p = d
   Smax=d
   if (S0==""):
       S0=[Smax,Smax]

   lamb = lamb0

   C = np.zeros((N + 1,2))
   S = np.zeros((N + 1,2))
   E = np.zeros(N + 1)
   V = np.zeros((N + 1,2))
   A = np.zeros((N + 1,2))
   phi = np.zeros((N + 1,2))

   C[0,0] = C0[0]
   S[0,0] = S0[0]
   C[0,1] = C0[1]
   S[0,1] = S0[1]
   E[0] = E0

   for i in range(N):
       lamb = lamb + m_lambda
       phi[i,:] = C[i,:] - S[i,:] - E[i]
       V[i,0] = max(0, min(phi[i,0], 1))
       V[i,1] = max(0, min(phi[i,1], 1))
       A[i,:] = q * V[i,:] + np.random.poisson(lamb, size=1) / Rmax * q * (1 - V[i,:])
       pj=p+beta*math.exp(-A[i,1])
       C[i + 1,0] = (1 - d) * C[i,0] + b * min(1, 1 - C[i,0]) * A[i,0]+alpha*A[i,1]
       S[i + 1,0] = S[i,0] + pj * max(0, Smax - S[i,0]) - h * C[i,0] - k * A[i,0]
       C[i + 1,1] = (1 - d) * C[i,1] + b * min(1, 1 - C[i,1]) * A[i,1]
       S[i + 1,1] = S[i,1] + p * max(0, Smax - S[i,1]) - h * C[i,1] - k * A[i,1]
       if (t[i]>200):
           E[i+1]=E[i]
       else: 
           E[i + 1] = E[i] - m_e
   return V, A, C, S, E

# essayer de changer E
#test

# # CONDITIONS INITIALES
N = 300
t = np.linspace(0, N, N + 1)  
d = 0.4
# smax valzur max qu'il peut atteindre'
V, A, C, S, E = modele(t, d, E0=0.7, C0=[0.8,0.2],S0=[0.05,0.8])
#q=0.8

# PLOT
plt.subplot(2, 1, 1)
plt.plot(t, V[:,0], label='V')
plt.plot(t, A[:,0], label='A')
plt.plot(t, C[:,0], label='C')
plt.plot(t, S[:,0], label='S')
plt.plot(t, E, label='E')
plt.axhline(y=0.85, color='r', linestyle='--', label='seuil de vulnérabilité')
plt.xlabel('Temps')
plt.ylabel('Valeurs')
plt.title('Évolution des valeurs au fil du temps  du patient 1')
plt.grid(True)

# PLOT
plt.subplot(2, 1, 2)
plt.plot(t, V[:,1], label='V')
plt.plot(t, A[:,1], label='A')
plt.plot(t, C[:,1], label='C')
plt.plot(t, S[:,1], label='S')
plt.plot(t, E, label='E')
plt.axhline(y=0.85, color='r', linestyle='--', label='seuil de vulnérabilité')
plt.xlabel('Temps')
plt.ylabel('Valeurs')
plt.title('Évolution des valeurs au fil du patient 2')
plt.legend()
plt.grid(True)

plt.show()


