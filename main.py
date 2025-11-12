from typing import List, Dict
from constraint import Problem

""" Мій солвер """

def is_clause_satisfied(clause, assignment):
    # перевіряє, чи клауза вже істинна
    for var, val in clause:
        if var in assignment and assignment[var] == val:
            return True
    return False

def is_clause_conflict(clause, assignment):
    # Перевіряє, чи клауза вже точно хибна
    return all(var in assignment and assignment[var] != val for var, val in clause)

def backtrack_all(variables: List[str], clauses: List[List[tuple]], assignment: Dict[str, bool], solutions: List[Dict[str, bool]]):
    # Пошук усіх рішень через backtracking
    # Якщо всі змінні присвоєні — перевіряємо формулу
    if len(assignment) == len(variables):
        if all(is_clause_satisfied(c, assignment) for c in clauses):
            solutions.append(assignment.copy())
        return

    # Беремо наступну змінну
    var = variables[len(assignment)]

    for val in [True, False]:
        new_assign = assignment.copy()
        new_assign[var] = val

        # Якщо жодна клауза не стала хибною — продовжуємо пошук
        if not any(is_clause_conflict(c, new_assign) for c in clauses):
            backtrack_all(variables, clauses, new_assign, solutions)

def solve_3sat_all(variables, clauses):
    solutions = []
    backtrack_all(variables, clauses, {}, solutions)
    return solutions


# приклад
variables = ["x1", "x2", "x3", "x4"]
clauses = [
    [("x1", True), ("x2", False), ("x3", True)],
    [("x1", False), ("x2", True), ("x4", True)]
]

solutions = solve_3sat_all(variables, clauses)

if solutions:
    print(f"Знайдено {len(solutions)} рішень:")
    for s in solutions:
        print(s)
else:
    print("Формула незадовільна.")

""" Перевірка коректності """

print("Перевірка коректності")

# Створюємо CSP
problem = Problem()

# Змінні (кожна може бути True або False)
vars = ["x1", "x2", "x3", "x4"]
problem.addVariables(vars, [True, False])

# (x1 ∨ ¬x2 ∨ x3)
def clause1(x1, x2, x3):
    return x1 or (not x2) or x3

problem.addConstraint(clause1, ["x1", "x2", "x3"])

# (¬x1 ∨ x2 ∨ x4)
def clause2(x1, x2, x4):
    return (not x1) or x2 or x4

problem.addConstraint(clause2, ["x1", "x2", "x4"])

# Знаходимо всі можливі рішення
solutions = problem.getSolutions()

# Виводимо результат
print("Кількість знайдених рішень:", len(solutions))
for s in solutions:
    print(s)