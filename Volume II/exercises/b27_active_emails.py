# B27 | Filter and project structured records

def active_emails(users: list[dict]) -> list[str]:
    result = []

    for user in users:
        if user["active"]:
            result.append(user["email"])

    return result

def main() -> None:
    users = [{"email":"a@x.com","active":True},{"email":"b@x.com","active":False}]

    print(f"Active users: {active_emails(users)}")

if __name__ == "__main__":
    main()
