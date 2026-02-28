import requests
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('TOKEN')

def create_yandex_disk_folder(token, folder_name):
    headers = {'Authorization': token}
    params = {'path': folder_name}

    response = requests.put(
        'https://cloud-api.yandex.net/v1/disk/resources',
        params=params,
        headers=headers
    )

    if response.status_code == 201:
        return True
    else:
        return False


def check_is_folder_exists(token, folder_name):
    if not isinstance(folder_name, str):
        raise TypeError("Имя папки должно быть строкой")

    response = requests.get(
        "https://cloud-api.yandex.net/v1/disk/resources",
        headers={'Authorization': token},
        params={"path": folder_name}
    )

    return response.status_code == 200


def delete_yandex_disk_folder(token, folder_name):
    headers = {'Authorization': token}
    params = {'path': folder_name}

    response = requests.delete(
        'https://cloud-api.yandex.net/v1/disk/resources',
        params=params,
        headers=headers
    )

    return response.status_code == 204
