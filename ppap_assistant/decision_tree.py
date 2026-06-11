def identify_scenario():
    print("\nWhat task did you receive?")
    print("1. Supplier is new or cannot be found in IQS BDB")
    print("2. Part number is not allocated / not visible in IQS")
    print("3. First PPAP for supplier, part, or tool")
    print("4. New tool, replacement tool, or tool transfer")
    print("5. Drawing revision changed")
    print("6. BOM changed but drawing did not change")
    print("7. Supplier submitted PPAP package")
    print("8. Need to request Target Report from PQA")
    print("9. Need to plan PQA PPAP / measurement / X-Ray tasks")

    mapping = {
        "1": "A",
        "2": "B",
        "3": "C",
        "4": "D",
        "5": "E",
        "6": "F",
        "7": "G",
        "8": "H",
        "9": "I",
    }

    while True:
        choice = input("\nChoose 1-9: ").strip()
        if choice in mapping:
            return mapping[choice]
        print("Invalid choice. Please enter a number from 1 to 9.")
