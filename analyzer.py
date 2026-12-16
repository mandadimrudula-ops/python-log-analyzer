from collections import Counter

# Step 1: Read the log file
try:
    with open("logs.txt", "r") as file:
        logs = file.readlines()

    # Step 2: Count log message types
    counts = Counter()

    errors = []
    warnings = []

    for line in logs:
        line = line.strip()

        if line.startswith("ERROR:"):
            counts["ERROR"] += 1
            errors.append(line)

        elif line.startswith("WARNING:"):
            counts["WARNING"] += 1
            warnings.append(line)

        elif line.startswith("INFO:"):
            counts["INFO"] += 1

    # Step 3: Display the report
    print("\n========== LOG ANALYSIS REPORT ==========")

    print("Total log messages:", len(logs))
    print("INFO messages:", counts["INFO"])
    print("WARNING messages:", counts["WARNING"])
    print("ERROR messages:", counts["ERROR"])

    # Step 4: Display errors
    print("\n---------- ERROR DETAILS ----------")

    if errors:
        for error in errors:
            print(error)
    else:
        print("No errors found.")

    # Step 5: Display warnings
    print("\n---------- WARNING DETAILS ----------")

    if warnings:
        for warning in warnings:
            print(warning)
    else:
        print("No warnings found.")

    print("\n========== ANALYSIS COMPLETED ==========")

except FileNotFoundError:
    print("Error: logs.txt file not found!")