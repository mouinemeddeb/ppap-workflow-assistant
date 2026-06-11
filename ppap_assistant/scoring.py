def run_readiness_check(checklist):
    print("\nREADINESS CHECK")
    print("-" * 70)

    total = len(checklist["validation_checks"])
    completed = 0
    missing = []

    for item in checklist["validation_checks"]:
        answer = input(f"Completed? {item} [y/n]: ").strip().lower()
        if answer in ["y", "yes"]:
            completed += 1
        else:
            missing.append(item)

    score = round((completed / total) * 100) if total else 0

    print("\nRESULT")
    print("-" * 70)
    print(f"Readiness score: {score}%")

    if score == 100:
        print("Status: READY")
    elif score >= 75:
        print("Status: ALMOST READY")
    else:
        print("Status: NOT READY")

    if missing:
        print("\nMissing items:")
        for item in missing:
            print(f"  - {item}")
