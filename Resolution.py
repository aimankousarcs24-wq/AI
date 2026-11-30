# WEEK-9: FOL RESOLUTION
print("======================================")
print(" FIRST ORDER LOGIC RESOLUTION")
print("======================================")
# STEP 1: Given FOL Statements
print("\n--- STEP 1: KNOWLEDGE BASE ---")
kb = [
    "a. For all x: Food(x) -> Likes(John,x)",
    "b. Food(Apple) AND Food(Vegetables)",
    "c. For all x,y: (Eats(x,y) AND ~Killed(x)) -> Food(y)",
    "d. Eats(Anil,Peanuts) AND Alive(Anil)",
    "e. For all x: Eats(Anil,x) -> Eats(Harry,x)",
    "f. For all x: ~Killed(x) -> Alive(x)",
    "g. For all x: Alive(x) -> ~Killed(x)"
]
for item in kb:
    print(item)
print("\nQuery: Likes(John,Peanuts)")
# STEP 2: Eliminate implications
print("\n--- STEP 2: ELIMINATE IMPLICATIONS ---")
converted = [
    "a. ~Food(x) OR Likes(John,x)",
    "b. Food(Apple) AND Food(Vegetables)",
    "c. ~Eats(x,y) OR Killed(x) OR Food(y)",
    "d. Eats(Anil,Peanuts) AND Alive(Anil)",
    "e. ~Eats(Anil,x) OR Eats(Harry,x)",
    "f. Killed(x) OR Alive(x)",
    "g. ~Alive(x) OR ~Killed(x)"
]
for item in converted:
    print(item)
# STEP 3: Standardize variables
print("\n--- STEP 3: STANDARDIZE VARIABLES ---")
standard = [
    "a. ~Food(x) OR Likes(John,x)",
    "b. Food(Apple) AND Food(Vegetables)",
    "c. ~Eats(y,z) OR Killed(y) OR Food(z)",
    "d. Eats(Anil,Peanuts) AND Alive(Anil)",
    "e. ~Eats(Anil,w) OR Eats(Harry,w)",
    "f. Killed(g) OR Alive(g)",
    "g. ~Alive(k) OR ~Killed(k)"
]
for item in standard:
    print(item)
# STEP 4: Drop universal quantifiers
# Split conjunctions and form CNF clauses
print("\n--- STEP 4: FINAL CNF CLAUSES ---")
clauses = [
    "~Food(x) OR Likes(John,x)",
    "Food(Apple)",
    "Food(Vegetables)",
    "~Eats(y,z) OR Killed(y) OR Food(z)",
    "Eats(Anil,Peanuts)",
    "Alive(Anil)",
    "~Eats(Anil,w) OR Eats(Harry,w)",
    "Killed(g) OR Alive(g)",
    "~Alive(k) OR ~Killed(k)"
]
for i, clause in enumerate(clauses, start=1):
    print(str(i) + ".", clause)
# STEP 5: Negate the goal
print("\n--- STEP 5: NEGATE THE QUERY ---")
print("Original Query : Likes(John,Peanuts)")
print("Negated Query : ~Likes(John,Peanuts)")
# STEP 6: Resolution proof
print("\n--- STEP 6: RESOLUTION PROOF ---")
proof = [
    ("1", "Negate Goal",
     "~Likes(John,Peanuts)"),
    ("2", "Resolve with Clause 1 using {x/Peanuts}",
     "~Food(Peanuts)"),
    ("3", "Resolve with Clause 4 using {z/Peanuts}",
     "~Eats(y,Peanuts) OR Killed(y)"),
    ("4", "Resolve with Clause 5 using {y/Anil}",
     "Killed(Anil)"),
    ("5", "Resolve with Clause 9 using {k/Anil}",
     "~Alive(Anil)"),
    ("6", "Resolve with Clause 6",
     "{} (Empty Clause)")
]
for number, operation, result in proof:
    print("\nStep", number, ":", operation)
    print(" Result =>", result)
# Final conclusion
print("\n======================================")
print(" CONCLUSION")
print("======================================")
print("Empty clause obtained: {}")
print("Contradiction is reached.")
print("Hence, John likes Peanuts is PROVED.")
