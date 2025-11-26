# pragma version 0.4.3
# @license MIT

import favorites

initializes: favorites

exports: (
    favorites.__interface__,
)


@deploy
def __init__():
    favorites.__init__()
    print(favorites.my_favorite_number)


@external
def add_five(new_num: uint256):
    favorites.my_favorite_number = new_num + 5