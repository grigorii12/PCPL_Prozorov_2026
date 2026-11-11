import json
import re
import sys

from cm_timer import cm_timer_1
from field import field
from gen_random import gen_random
from print_result import print_result
from unique import Unique


@print_result
def f1(data):
    return sorted(Unique(field(data, "job-name"), ignore_case=True), key=str.casefold)


@print_result
def f2(names):
    return list(filter(lambda name: re.match(r"программист\b", name, re.IGNORECASE), names))


@print_result
def f3(names):
    return list(map(lambda name: f"{name} с опытом Python", names))


@print_result
def f4(names):
    salaries = gen_random(len(names), 100_000, 200_000)
    return [f"{name}, зарплата {salary} руб." for name, salary in zip(names, salaries)]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Укажи путь к JSON-файлу с вакансиями.")

    with open(sys.argv[1], encoding="utf-8") as file:
        data = json.load(file)

    with cm_timer_1():
        f4(f3(f2(f1(data))))
