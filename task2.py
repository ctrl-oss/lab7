from collections import defaultdict

data = [
    [ # 1st test (ordinary values)
        {'user': 'ann', 'sum': 100},
        {'user': 'bob', 'sum': 200},
        {'user': 'ann', 'sum': 320},
        {'user': 'bob', 'sum': 100}
    ],
    [], # 2nd test (no values)
    [ # 3rd test (missing fields)
        {'user': 'ann', 'sum': 50},
        {'sum': 30},               # нет 'user'
        {'user': 'bob'},           # нет 'sum'
        {'user': 'ann', 'sum': 70}
    ],
    [ # 4th test (wrong 'sum' field type)
        {'user': 'ann', 'sum': '100'},   # строка вместо числа
        {'user': 'ann', 'sum': 50},
        {'user': 'bob', 'sum': None},    # None
        {'user': 'bob', 'sum': 'abc'},   # нечисловая строка
        {'user': 'ann', 'sum': 30}
    ],
    [ # 5th test (wrong 'user' field type)
        {'user': 123, 'sum': 100},       # user — число
        {'user': None, 'sum': 50},       # user — None
        {'user': 'bob', 'sum': 200}
    ],
    [ # 6th test (empty 'user' fields)
        {'user': 'ann', 'sum': 10},
        {'user': '', 'sum': 100},        # пустой user
        {'user': 'ann', 'sum': 20},
        {'user': '  ', 'sum': 50}        # только пробелы
    ]
];

d = defaultdict(int);
for dataset in data:
    for record in dataset:
        try:
            if (record['user'].strip() != ''): d[record['user']] += record['sum'];
        except (TypeError, KeyError, AttributeError):
            continue;
    print(sorted(d.items()));
    d = defaultdict(int);

# print(d);