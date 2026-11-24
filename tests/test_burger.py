from unittest.mock import Mock

import pytest

from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE
from tests import data


def test_set_buns_assigns_selected_bun(bun):
    burger = Burger()
    burger.set_buns(bun)

    assert burger.bun is bun


def test_add_ingredient_appends_in_order(ingredients):
    burger = Burger()
    for ingredient in ingredients:
        burger.add_ingredient(ingredient)

    assert burger.ingredients == ingredients


def test_remove_ingredient_removes_selected_layer(ingredients):
    burger = Burger()
    burger.ingredients = ingredients.copy()
    burger.remove_ingredient(0)

    assert burger.ingredients == [ingredients[1]]


def test_move_ingredient_preserves_other_layers(ingredients):
    burger = Burger()
    sauce, filling = ingredients
    cheese = Mock(spec=Ingredient)
    burger.ingredients = [sauce, filling, cheese]
    burger.move_ingredient(2, 0)

    assert burger.ingredients == [cheese, sauce, filling]


@pytest.mark.parametrize('layer_count, expected_price', [(0, data.BUN_HALVES_PRICE), (2, data.BURGER_PRICE)])
def test_price_includes_both_bun_halves_and_every_layer(
    bun, ingredients, layer_count, expected_price
):
    burger = Burger()
    burger.bun = bun
    burger.ingredients = ingredients[:layer_count]

    assert burger.get_price() == expected_price


def test_receipt_shows_layers_in_order_and_total(bun, ingredients):
    burger = Burger()
    burger.bun = bun
    burger.ingredients = ingredients

    assert burger.get_receipt() == (
        f'(==== {data.BUN_NAME} ====)\n'
        f'= {INGREDIENT_TYPE_SAUCE.lower()} {data.SAUCE_NAME} =\n'
        f'= {INGREDIENT_TYPE_FILLING.lower()} {data.FILLING_NAME} =\n'
        f'(==== {data.BUN_NAME} ====)\n\n'
        f'Price: {data.BURGER_PRICE}'
    )
