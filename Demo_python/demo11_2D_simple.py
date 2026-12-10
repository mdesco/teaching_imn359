import matplotlib.pyplot as plt
import numpy as np
from fonctions.io import read_data
from plot_wavelet import plot_wavelet

A = np.zeros((8,8))
A[3:5,3:5] = 1
print(A)
plt.imshow(A, cmap='gray')
plt.colorbar()
plt.show()

# Calcul de la moyenne et des différences pour obtenir `coarse` et `details`.
# Normalisation par 1/sqrt(2) pour conserver l'orthogonalité.
Coarse_rows = (A[::2,:] + A[1::2,:]) / 2
Detail_rows = (A[::2,:] - A[1::2,:]) / 2
A = np.concatenate((Coarse_rows, Detail_rows))
print(A)
plt.imshow(A, cmap='gray')
plt.colorbar()
plt.show()

Coarse_col = (A[:,::2] + A[:,1::2]) / 2
Detail_col = (A[:,::2] - A[:,1::2]) / 2
A = np.concatenate((Coarse_col, Detail_col), 1)
print(A)
plt.imshow(A, cmap='gray')
plt.colorbar()
plt.show()

plot_wavelet(A, Jmin=2)
plt.show()



