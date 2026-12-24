try:
    score = float(input("Enter CVSS score: "))
    if score < 0 or score > 10:
        print("Invalid CVSS score")
    elif score >= 9.0:
        print("Critical")
    elif score >= 7.0:
        print("High")
    elif score >= 4.0:
        print("Medium")
    elif score >= 0.1:
        print("Low")
    else:
        print("None")
except ValueError:
    print("Invalid input. Please enter a numeric CVSS score.")