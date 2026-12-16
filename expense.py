import json, sys
from datetime import date
from pathlib import Path

FILE = Path("expenses.json")

def load():
    return json.loads(FILE.read_text()) if FILE.exists() else []

def save(data):
    FILE.write_text(json.dumps(data, indent=2))

def add(amount, category):
    data = load()
    data.append({"date": str(date.today()),
                 "amount": float(amount),
                 "category": category})
    save(data)
    print(f"Added {amount} to {category}")

def show():
    for e in load():
        print(f"{e['date']}  {e['category']:<12} {e['amount']:>8.2f}")

def total():
    print(f"Total: {sum(e['amount'] for e in load()):.2f}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python expense.py add <amount> <category> | list | total")
        return
    cmd = sys.argv[1]
    if cmd == "add" and len(sys.argv) == 4:
        add(sys.argv[2], sys.argv[3])
    elif cmd == "list":
        show()
    elif cmd == "total":
        total()
    else:
        print("Invalid command")

if __name__ == "__main__":
    main()
