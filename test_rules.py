LIMIT_CASES = [
    (300, False, True),   # TC1
    (301, False, False),  # TC2
]

SPECIAL_CASES = [
    (False, True, 0),  # TC3
    (False, True, 2),  # TC4
    (False, True, 3),  # TC5
    (False, True, 4),  # TC6
    (True, True, 1),   # TC7
    (True, False, 0),  # TC8
]
