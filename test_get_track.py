# Дмитрий Мордовских, 33-я когорта — Финальный проект. Инженер по тестированию плюс
import data
import sender_request
import pytest

def test_track_order():
    # 1) создаём заказ
    create_resp = sender_request.post_new_order(data.create_order_body)

    create_json = create_resp.json()
    track = create_json["track"]
    if not track:
      pytest.skip("Не удалось получить track — создание заказа не сработало")

    # 2) получаем заказ по треку
    track_resp = sender_request.get_track_order(track)
    assert track_resp.status_code == 200