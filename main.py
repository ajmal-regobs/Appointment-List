import argparse
from datetime import datetime

from db import init_schema
from appointments import add_appointment, remove_appointment, list_appointments


def parse_datetime(value: str) -> datetime:
    try:
        return datetime.fromisoformat(value)
    except ValueError as e:
        raise argparse.ArgumentTypeError(
            f"Invalid datetime '{value}'. Use ISO format, e.g. 2026-05-01T14:30"
        ) from e


def cmd_add(args: argparse.Namespace) -> None:
    appt = add_appointment(args.title, args.when, args.notes)
    print(f"Added appointment #{appt['id']}: {appt['title']} @ {appt['scheduled_at']}")


def cmd_remove(args: argparse.Namespace) -> None:
    if remove_appointment(args.id):
        print(f"Removed appointment #{args.id}")
    else:
        print(f"No appointment found with id {args.id}")


def cmd_list(_: argparse.Namespace) -> None:
    rows = list_appointments()
    if not rows:
        print("No appointments.")
        return
    print(f"{'ID':<5} {'WHEN':<27} {'TITLE':<30} NOTES")
    print("-" * 80)
    for r in rows:
        notes = r["notes"] or ""
        print(f"{r['id']:<5} {str(r['scheduled_at']):<27} {r['title']:<30} {notes}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Appointment list manager")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add an appointment")
    p_add.add_argument("title")
    p_add.add_argument("when", type=parse_datetime, help="ISO datetime, e.g. 2026-05-01T14:30")
    p_add.add_argument("--notes", default=None)
    p_add.set_defaults(func=cmd_add)

    p_rm = sub.add_parser("remove", help="Remove an appointment by id")
    p_rm.add_argument("id", type=int)
    p_rm.set_defaults(func=cmd_remove)

    p_ls = sub.add_parser("list", help="List all appointments")
    p_ls.set_defaults(func=cmd_list)

    return parser


def main() -> None:
    init_schema()
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
