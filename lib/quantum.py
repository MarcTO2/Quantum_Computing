from qiskit import QuantumCircuit
from qiskit_aer import Aer

# Create a quantum circuit
qc = QuantumCircuit(1, 1)
qc.h(0)  # Apply Hadamard gate
qc.measure(0, 0)  # Measure the qubit

# Use Aer's simulator
simulator = Aer.get_backend('qasm_simulator')
job = simulator.run(qc, shots=1024)
result = job.result()
counts = result.get_counts()

print("Measurement results:", counts)