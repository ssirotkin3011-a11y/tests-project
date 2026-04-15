import requests


class YandexDisk:

    BASE_URL = "https://cloud-api.yandex.net/v1/disk/resources"

    def __init__(self, token):
        self.headers = {
            "Authorization": f"OAuth {token}"
        }

    def create_folder(self, folder_name):
        params = {"path": folder_name}
        response = requests.put(self.BASE_URL, headers=self.headers, params=params)
        return response

    def get_files(self):
        response = requests.get(self.BASE_URL, headers=self.headers)
        return response