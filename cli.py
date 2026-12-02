import argparse
import sys
from gradebook.errors import GradebookError
from gradebook.parsing import load_file
from gradebook.grading import grade, passing
from gradebook.reports import list_records, summarise
from gradebook.storage import save, load
from gradebook.services import fetch
def build_parser():
    parser = argparse.ArgumentParser(
        description="Gradebook CLI"
    )
    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )
    # 1. Parse
    parse_parser = subparsers.add_parser("parse")
    parse_parser.add_argument("file")
    # 2. Grade
    grade_parser = subparsers.add_parser("grade")
    grade_parser.add_argument("score", type=int)
    # 3. List
    list_parser = subparsers.add_parser("list")
    list_parser.add_argument("file")
    list_parser.add_argument(
        "--passing",
        action="store_true"
    )
    # 4. Summary
    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("file")
    # 5. Save
    save_parser = subparsers.add_parser("save")
    save_parser.add_argument("file")
    save_parser.add_argument("output")
    # 6. Fetch
    fetch_parser = subparsers.add_parser("fetch")
    fetch_parser.add_argument("trainee_id", type=int)
    return parser
def main():
    parser = build_parser()
    args = parser.parse_args()
    try:
        if args.command == "parse":
            records = load_file(args.file)
            for record in records:
                print(record)
        elif args.command == "grade":
            print(grade(args.score))
        elif args.command == "list":
            records = load_file(args.file)
            results = list_records(
                records,
                passing_only=args.passing
            )
            for record in results:
                print(record)
        elif args.command == "summary":
            records = load_file(args.file)
            print(summarise(records))
        elif args.command == "save":
            records = load_file(args.file)
            save(records, args.output)
            print("Records saved successfully.")
        elif args.command == "fetch":
            result = fetch(args.trainee_id)
            print(result)
        return 0
    except GradebookError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
if __name__ == "__main__":
    sys.exit(main())
