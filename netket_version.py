import netket as nk

N = 3

hi = nk.hilbert.Spin(s=1/2, N=N)
graph = nk.graph.Chain(N, pbc=False)

H = nk.operator.Ising(
    hilbert=hi,
    graph=graph,
    h=1.0,
    J=-1.0,
)

E, V = nk.exact.full_ed(H, compute_eigenvectors=True)

print("Hilbert space:", hi)
print("Dimension:", hi.n_states)
print("\nEnergies:")
print(E)
print("\nGround-state energy:")
print(E[0])
print("\nGround-state vector:")
print(V[:, 0])