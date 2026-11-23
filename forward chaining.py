# Forward Chaining in First Order Logic
# Step 1: Initial Knowledge Base
KB = {
    ("American", "Robert"),
    ("Enemy", "A", "America"),
    ("Owns", "A", "T1"),
    ("Missile", "T1")
}
print("Initial Knowledge Base:")
for fact in sorted(KB):
    print(fact)
# Step 2: Forward Chaining
changed = True
while changed:
    changed = False
    new_facts = set()
    for fact in KB:
        # Rule 1: Enemy -> Hostile
        if fact[0] == "Enemy":
            if fact[2] == "America":
                new_facts.add(("Hostile", fact[1]))
        # Rule 2: Missile -> Weapon
        if fact[0] == "Missile":
            new_facts.add(("Weapon", fact[1]))
    # Rule 3: Missile AND Owns -> Sells
    for missile in KB:
        if missile[0] == "Missile":
            x = missile[1]
            if ("Owns", "A", x) in KB:
                new_facts.add(
                    ("Sells", "Robert", x, "A")
                )
    # Rule 4: Apply the crime rule
    if ("American", "Robert") in KB:
        for fact in new_facts | KB:
            if fact[0] == "Weapon":
                x = fact[1]
                if ("Sells", "Robert", x, "A") in new_facts | KB:
                    if ("Hostile", "A") in new_facts | KB:
                        new_facts.add(
                            ("Criminal", "Robert")
                        )
    # Add only new facts
    for fact in new_facts:
        if fact not in KB:
            KB.add(fact)
            changed = True
            print("New Fact:", fact)
# Step 3: Check the goal
print("\nFinal Result:")
if ("Criminal", "Robert") in KB:
    print("Robert is Criminal")
else:
    print("Query cannot be proved")
