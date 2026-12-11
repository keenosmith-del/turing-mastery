# F14 | Determine whether a year is a leap year


def is_leap_year(year: int) -> bool:
    if year % 400 == 0:
        return True

    if year % 100 == 0:
        return False

    if year % 4 == 0:
        return True

    return False


def main() -> None:
    year = int(input("Enter year: "))

    if is_leap_year(year):
        print(f"{year} is a leap year")
    else:
        print(f"{year} is not a leap year")


if __name__ == "__main__":
    main()
