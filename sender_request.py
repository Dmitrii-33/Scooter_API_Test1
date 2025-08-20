import config 
import data
import requests

#создаем заказ
def post_new_order(body):
    return requests.post(config.BASE_URL + config.CREATE_ORDER, json=body)

#получаем трек номер
def get_track_order(track):
    return requests.get(config.BASE_URL + config.GET_TRACK, params={"t": str(track)})
