from qiskit import QuantumCircuit
from qiskit.visualization import circuit_drawer

# Create a Bell state (entanglement)
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

print("Qiskit is working! Here is your circuit:")
print(qc.draw())