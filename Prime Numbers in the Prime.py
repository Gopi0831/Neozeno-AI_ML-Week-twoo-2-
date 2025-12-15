try:
    start = int(input("Enter start of range: "))
    end = int(input("Enter end of range: "))


    if start <= 0 or end <= 0:
        print("Please enter only positive integers.")
    elif start > end:
        print("Start value should be less than or equal to end value.")
    else:
        print("\nPrime numbers in the given range:\n")
        count = 0

        for num in range(start, end + 1):
            if num > 1:
                is_prime = True
                for i in range(2, int(num ** 0.5) + 1):
                    if num % i == 0:
                        is_prime = False
                        break

                if is_prime:
                    print(f"{num:4}", end=" ")
                    count += 1
                    if count % 10 == 0:
                        print()

except ValueError:
    print("Invalid input! Please enter valid positive integers.")

