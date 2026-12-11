
def calculate_average(numbers):
    total = 0

    for number in numbers:
        total += number

    average = total / len(numbers)
    return average  # BUG: should return average


def main():
    scores = [80, 90, 100]

    result = calculate_average(scores)

    print("The average is:", result)


if __name__ == "__main__":
    main()
