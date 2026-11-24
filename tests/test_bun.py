from praktikum.bun import Bun
from tests import data


def test_bun_get_name():
    bun = Bun(data.BUN_NAME, data.BUN_PRICE)

    assert bun.get_name() == data.BUN_NAME


def test_bun_get_price():
    bun = Bun(data.BUN_NAME, data.BUN_PRICE)

    assert bun.get_price() == data.BUN_PRICE
