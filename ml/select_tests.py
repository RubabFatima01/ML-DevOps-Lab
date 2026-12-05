import sys

MAPPING = {
    "app/orders.py": "tests/test_orders.py",
    "app/payments.py": "tests/test_payments.py",
    "app/users.py": "tests/test_users.py",
}

def main():
    changed = sys.argv[1:]
    selected = []

    for f in changed:
        f = f.replace("\\", "/")
        if f in MAPPING:
            test_file = MAPPING[f]
            if test_file not in selected:
                selected.append(test_file)

    if not selected:
        print("pytest")
    else:
        print("pytest " + " ".join(selected))

if __name__ == "__main__":
    main()