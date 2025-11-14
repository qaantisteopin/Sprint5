from selenium import webdriver
from selenium.webdriver.chrome.service import Service

webdriver.Chrome(service=Service(r"C:\WebDriver\bin\yandexdriver.exe"))
