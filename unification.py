# Unification in First Order Logic
def is_variable(term):
    return term in ['x', 'y', 'z', 'X', 'Y', 'Z']
def apply_substitution(term, subst):
    while term in subst:
        term = subst[term]
    return term
def unify(expr1, expr2):
    # Check predicate names
    if expr1[0] != expr2[0]:
        return "FAILURE"
    # Check number of arguments
    if len(expr1[1]) != len(expr2[1]):
        return "FAILURE"
    subst = {}
    # Compare arguments one by one
    for a, b in zip(expr1[1], expr2[1]):
        a = apply_substitution(a, subst)
        b = apply_substitution(b, subst)
        if a == b:
            continue
        if is_variable(a):
            subst[a] = b
        elif is_variable(b):
            subst[b] = a
        else:
            return "FAILURE"
    return subst
# Six test cases
test_cases = [
    (("P", ["x", "y"]), ("P", ["10", "20"])),
    (("Eats", ["x", "Apple"]), ("Likes", ["Riya", "Apple"])),
    (("P", ["x", "y"]), ("P", ["10"])),
    (("P", ["Apple"]), ("P", ["Mango"])),
    (("Knows", ["John", "x"]), ("Knows", ["x", "Elizabeth"])),
    (("P", ["a", "b"]), ("P", ["x", "x"]))
]
# Execute all test cases
for expr1, expr2 in test_cases:
    print("Expression 1:", expr1)
    print("Expression 2:", expr2)
    result = unify(expr1, expr2)
    print("Unification Result:", result)
    if result != "FAILURE":
        print("Unification Successful")
        unified = []
        for arg in expr1[1]:
            unified.append(apply_substitution(arg, result))
        print("Unified Expression:", expr1[0], unified)
    else:
        print("Unification Failed")
    print()
