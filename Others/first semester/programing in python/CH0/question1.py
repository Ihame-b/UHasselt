# student: [YOUR NAME]
# number: [YOUR STUDENT NUMBER]

from typing import List, Dict, Tuple

"""
Write a function ``return_money`` that takes three arguments:
 * cash_register: a dictionary that represents the money in the cash register.
                  The key is the amount of the coin and the value is the number of coins of that amount.
 * cost: the cost of the purchase.
 * received: the amount of money that was received.

The function should return a list of tuples
where each tuple represents value of the coin and the number of coins of that amount.
We want to have the smallest possible amount of coins.

You may assume
* that the only amount of coins is 1, 2, 5, 10, 20, and 50.
* there is always enough money to give a correct number of change
* if the coin is not in the dictionary ``cash_register``, the available number of coins is 0
* We only work with positive natural numbers

If there is no change, return an empty list.

Examples in the docstring of the function template.
"""


def return_money(cash_register: Dict[int, int], cost: int, received: int) -> List[Tuple[int, int]]:
    """
    >>> return_money({1: 5, 2: 2}, 3, 5)
    [(2, 1)]

    >>> return_money({1: 5, 2: 1}, 1, 5)
    [(2, 1), (1, 2)]

    >>> return_money({1: 10}, 10.0, 10.0)
    []
    """
    pass
