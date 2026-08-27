import pytest
from selenium import webdriver
import random
import string
import requests
import urls

# ==========================================
# ФИКСТУРА БРАУЗЕРА (Кроссбраузерность)
# ==========================================
@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
    elif request.param == "firefox":
        driver = webdriver.Firefox()
    
    driver.set_window_size(1920, 1080)
    yield driver
    driver.quit()

# ==========================================
# ФИКСТУРА ПОЛЬЗОВАТЕЛЯ (API)
# ==========================================
def generate_random_string(length=10):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))

@pytest.fixture
def test_user():
    # Генерируем тестовые данные
    email = f"test_user_{generate_random_string(5)}@yandex.ru"
    password = "password123"
    payload = {
        "email": email,
        "password": password,
        "name": "TestUserUi"
    }
    
    
    response = requests.post(urls.API_USER_REGISTER, json=payload)
    access_token = response.json().get("accessToken")
    
    
    yield payload
    
    
    if access_token:
        requests.delete(urls.API_USER_DELETE, headers={"Authorization": access_token})