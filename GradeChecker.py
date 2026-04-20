
def grades():
    score = float(input("Enter Score (0-100): "))

    if score > 100:
        print("Error")
    elif score > 90:
        print("A")
    elif score >= 80:
        print("B")
    elif score >= 70:
        print("C")
    elif score >= 60:
        print("D")
    else:
        print("F")

grades()
 