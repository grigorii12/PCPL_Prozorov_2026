class Unique:
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get("ignore_case", False)
        self.seen = []

    def __iter__(self):
        return self

    def __next__(self):
        for item in self.items:
            key = item
            if self.ignore_case and isinstance(item, str):
                key = item.casefold()

            if key not in self.seen:
                self.seen.append(key)
                return item

        raise StopIteration


if __name__ == "__main__":
    print(list(Unique([1, 1, 2, 2])))
    print(list(Unique(number for number in [1, 2, 1, 3])))
    print(list(Unique(["A", "a", "B", "b"])))
    print(list(Unique(["A", "a", "B", "b"], ignore_case=True)))
