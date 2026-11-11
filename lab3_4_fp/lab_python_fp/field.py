def field(items, *args):
    assert len(args) > 0

    for item in items:
        if len(args) == 1:
            value = item.get(args[0])
            if value is not None:
                yield value
        else:
            selected = {
                key: item[key]
                for key in args
                if item.get(key) is not None
            }
            if selected:
                yield selected


if __name__ == "__main__":
    goods = [
        {"title": "Ковёр", "price": 2000, "color": "green"},
        {"title": "Диван", "color": "black"},
    ]

    print(list(field(goods, "title")))
    print(list(field(goods, "title", "price")))
