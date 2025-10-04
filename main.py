import pyomo.environ as pyo
from pyomo.environ import *
from pyomo.opt import SolverFactory


model = pyo.ConcreteModel()
model.C = pyo.Var(range(1, 4))
model.n = pyo.Var(range(1, 4), within=Integers, bounds=(0, 1000))

C = model.C
n = model.n

# Objective function
model.obj = pyo.Objective(expr=pyo.summation(C))

# Constraint
model.total = pyo.Constraint(expr=pyo.summation(n) == 2100)
model.C1 = pyo.Constraint(expr= C[1] == .01*n[1]**2 + 2*n[1])
model.C2 = pyo.Constraint(expr= C[2] == 6*n[2])
model.C3 = pyo.Constraint(expr= C[3] == 7*n[3])

opt = SolverFactory('couenne')
opt.solve(model)

print(f'n1: {pyo.value(n[1])}')
print(f'n2: {pyo.value(n[2])}')
print(f'n3: {pyo.value(n[3])}')
