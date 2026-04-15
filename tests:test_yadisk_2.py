import pytest
from src.yadisk import YandexDisk


TOKEN = "ВАШ_ТОКЕН_СЮДА"


@pytest.fixture
def yd():
    return YandexDisk(TOKEN)


def test_create_folder_success(yd):
    response = yd.create_folder("test_folder")

    assert response.status_code in (200, 201)


def test_create_folder_exists(yd):
    yd.create_folder("test_folder")

    response = yd.create_folder("test_folder")

    assert response.status_code == 409


def test_auth_fail():
    yd = YandexDisk("wrong_token")

    response = yd.create_folder("fail_folder")

    assert response.status_code == 401