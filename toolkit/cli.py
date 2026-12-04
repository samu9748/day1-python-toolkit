import argparse
from .crud import students
from .importers import import_csv, import_json
from .log_analyzer import analyze


def main():
    parser = argparse.ArgumentParser(description="PeakProSys Python Toolkit CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    add_p = sub.add_parser("add", help="Add a student")
    add_p.add_argument("--name", required=True)
    add_p.add_argument("--email", required=True)
    add_p.add_argument("--course", required=True)

    sub.add_parser("list", help="List all students")

    imp_p = sub.add_parser("import", help="Import CSV or JSON")
    imp_p.add_argument("path")

    sub.add_parser("logs", help="Analyze app.log")

    args = parser.parse_args()

    if args.cmd == "add":
        sid = students.create(name=args.name, email=args.email, course=args.course)
        print(f"Created student ID: {sid}")
    elif args.cmd == "list":
        for s in students.all():
            print(s)
    elif args.cmd == "import":
        fn = import_json if args.path.endswith(".json") else import_csv
        print(f"Imported {fn(args.path, students)} records")
    elif args.cmd == "logs":
        print(analyze())


if __name__ == "__main__":
    main()