from unittest.mock import Mock

import pytest

from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE
from tests import data


@pytest.fixture
def bun():
    bun = Mock(spec=Bun)
    bun.get_name.return_value = data.BUN_NAME
    bun.get_price.return_value = data.BUN_PRICE
    return bun


@pytest.fixture
def ingredients():
    sauce = Mock(spec=Ingredient)
    sauce.get_name.return_value = data.SAUCE_NAME
    sauce.get_type.return_value = INGREDIENT_TYPE_SAUCE
    sauce.get_price.return_value = data.SAUCE_PRICE

    filling = Mock(spec=Ingredient)
    filling.get_name.return_value = data.FILLING_NAME
    filling.get_type.return_value = INGREDIENT_TYPE_FILLING
    filling.get_price.return_value = data.FILLING_PRICE
    return [sauce, filling]
