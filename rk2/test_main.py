import unittest

from main import Department, GroupDepartment, StudentGroup
from main import task_g1, task_g2, task_g3


class TestQueries(unittest.TestCase):
    def setUp(self):
        self.departments = [
            Department(1, "Робототехника"),
            Department(2, "Автоматика"),
            Department(3, "Акустика"),
            Department(4, "Механика"),
        ]
        self.groups = [
            StudentGroup(11, "Р-11", 29, 1),
            StudentGroup(12, "А-11", 26, 2),
            StudentGroup(13, "А-12", 18, 2),
            StudentGroup(14, "АК-11", 21, 3),
        ]

    def test_g1(self):
        expected = {
            "Автоматика": ["А-11", "А-12"],
            "Акустика": ["АК-11"],
        }
        self.assertEqual(task_g1(self.departments, self.groups), expected)

    def test_g2(self):
        expected = [
            ("Акустика", 21),
            ("Автоматика", 26),
            ("Робототехника", 29),
        ]
        self.assertEqual(task_g2(self.departments, self.groups), expected)

    def test_g3(self):
        links = [
            GroupDepartment(11, 1),
            GroupDepartment(14, 3),
            GroupDepartment(12, 2),
            GroupDepartment(11, 2),
        ]
        expected = [
            ("А-11", "Автоматика"),
            ("Р-11", "Автоматика"),
            ("АК-11", "Акустика"),
            ("Р-11", "Робототехника"),
        ]
        result = task_g3(self.departments, self.groups, links)
        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
