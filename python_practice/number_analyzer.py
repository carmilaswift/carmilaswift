"""A small CLI exercise for practicing Python fundamentals.

Run:
    python python_practice/number_analyzer.py
"""


def main():
    raw_numbers = input("Enter numbers separated by spaces: ").strip()

    try:
        numbers = [float(value) for value in raw_numbers.split()]
    except ValueError:
        print("Please enter valid numbers separated by spaces.")
        return

    if not numbers:
        print("No numbers were provided.")
        return

    average = sum(numbers) / len(numbers)

    print("\nNumber summary")
    print(f"Count:   {len(numbers)}")
    print(f"Minimum: {min(numbers):g}")
    print(f"Maximum: {max(numbers):g}")
    print(f"Average: {average:g}")


if __name__ == "__main__":
    main()
