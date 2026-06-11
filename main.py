from ppap_assistant.decision_tree import identify_scenario
from ppap_assistant.checklists import CHECKLISTS
from ppap_assistant.scoring import run_readiness_check


def print_header():
    print("=" * 70)
    print("PPAP WORKFLOW ASSISTANT")
    print("Automotive Supplier Quality Decision-Support Tool")
    print("=" * 70)


def show_checklist(code):
    checklist = CHECKLISTS[code]

    print(f"\nRecommended Checklist: {code} - {checklist['title']}")
    print("-" * 70)

    print("\nPurpose:")
    print(checklist["purpose"])

    print("\nWhen to use:")
    print(checklist["when_to_use"])

    print("\nRequired inputs:")
    for item in checklist["required_inputs"]:
        print(f"  - {item}")

    print("\nRequired systems:")
    for item in checklist["systems"]:
        print(f"  - {item}")

    print("\nStep-by-step actions:")
    for i, step in enumerate(checklist["steps"], start=1):
        print(f"  {i}. {step}")

    print("\nValidation checks:")
    for item in checklist["validation_checks"]:
        print(f"  [ ] {item}")

    print("\nCommon errors:")
    for item in checklist["common_errors"]:
        print(f"  - {item}")

    print("\nExpected output:")
    print(checklist["expected_output"])

    print("\nDefinition of done:")
    print(checklist["definition_of_done"])


def main():
    print_header()

    while True:
        code = identify_scenario()
        show_checklist(code)

        answer = input("\nRun readiness check? yes/no: ").strip().lower()
        if answer in ["yes", "y"]:
            run_readiness_check(CHECKLISTS[code])

        again = input("\nIdentify another scenario? yes/no: ").strip().lower()
        if again not in ["yes", "y"]:
            print("\nDone. Always confirm unclear information with PMQ/PPE.")
            break


if __name__ == "__main__":
    main()
