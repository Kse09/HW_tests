import pytest
import requests
import os
from dotenv import load_dotenv
from src.task2 import create_yandex_disk_folder, check_is_folder_exists, delete_yandex_disk_folder, TOKEN
load_dotenv()

class TestYandexDisk:

    def setup_method(self):
        self.test_folder = "test_folder_pytest"
        if check_is_folder_exists(TOKEN, self.test_folder):
            delete_yandex_disk_folder(TOKEN, self.test_folder)

    def teardown_method(self):
        if check_is_folder_exists(TOKEN, self.test_folder):
            delete_yandex_disk_folder(TOKEN, self.test_folder)

    def test_folder_creation_success(self):
        result = create_yandex_disk_folder(TOKEN, self.test_folder)
        assert result == True, f"Папка '{self.test_folder}' не была создана"
        assert check_is_folder_exists(TOKEN, self.test_folder) == True, "Папка не обнаружена после создания"


    def test_check_existing_folder(self):
        create_yandex_disk_folder(TOKEN, self.test_folder)
        assert check_is_folder_exists(TOKEN, self.test_folder) == True, "Папка не найдена"

    def test_check_nonexistent_folder(self):
        nonexistent = "nonexistent_folder_12345"
        assert check_is_folder_exists(TOKEN, nonexistent) == False, f"Папка {nonexistent} есть на диске"

