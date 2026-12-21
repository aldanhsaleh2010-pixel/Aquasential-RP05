LIMIT_CASES = [
    (300, False, True),   # TC1
    (301, False, False),  # TC2
]

SPECIAL_CASES = [
    (False, True, 2, True),   # TC3
    (False, True, 3, False),  # TC4
] 