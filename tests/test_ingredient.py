import pytest

from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE
from tests import data


@pytest.mark.parametrize('ingredient_type', [INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING])
def test_ingredient_get_type(ingredient_type):
    ingredient = Ingredient(ingredient_type, data.SAUCE_NAME, data.SAUCE_PRICE)

    assert ingredient.get_type() == ingredient_type


def test_ingredient_get_name():
    ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, data.SAUCE_NAME, data.SAUCE_PRICE)

    assert ingredient.get_name() == data.SAUCE_NAME


def test_ingredient_get_price():
    ingredient = Ingredient(INGREDIENT_TYPE_FILLING, data.FILLING_NAME, data.FILLING_PRICE)

    assert ingredient.get_price() == data.FILLING_PRICE
