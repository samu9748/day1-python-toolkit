import csv
import json
from .crud import Repository
from .decorators import timer, handle_errors


@timer
@handle_errors(default=0)
def import_csv(path, repo: Repository):
    count = 0
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            repo.create(**row)
            count += 1
    return count


@timer
@handle_errors(default=0)
def import_json(path, repo: Repository):
    with open(path, encoding="utf-8") as f:
        rows = json.load(f)
    for row in rows:
        repo.create(**row)
    return len(rows)