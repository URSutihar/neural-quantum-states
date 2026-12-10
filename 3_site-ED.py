import numpy as np

sx = np.array([[0, 1], [1, 0]], float)
sz = np.array([[1, 0], [0, -1]], float)
I = np.eye(2)

H = (
    -np.kron(np.kron(sz, sz), I)
    -np.kron(np.kron(I, sz), sz)
    -np.kron(np.kron(sx, I), I)
    -np.kron(np.kron(I, sx), I)
    -np.kron(np.kron(I, I), sx)
)

E, V = np.linalg.eigh(H)

print("Hamiltonian:")
print(H)

print("\nEnergy eigenvalues:")
for i, e in enumerate(E):
    print(f"E{i} = {e:.6f}")

print(f"\nGround-state energy: {E[0]:.6f}")

print("\nGround-state vector:")
print(np.round(V[:, 0], 6))