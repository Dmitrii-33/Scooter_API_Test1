# Дмитрий Мордовских, 33-я когорта — Финальный проект. Инженер по тестированию плюс
import data
import sender_request
import pytest

def test_track_order():
    # 1) создаём заказ
    create_resp = sender_request.post_new_order(data.create_order_body)
    assert create_resp.status_code in (200, 201)

    create_json = create_resp.json()
    assert "track" in create_json
    track = create_json["track"]

    # 2) получаем заказ по треку
    track_resp = sender_request.get_track_order(track)
    assert track_resp.status_code == 200