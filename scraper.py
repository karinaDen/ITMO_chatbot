from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import fitz  
import os



def download_curriculum_pdf(url, download_dir):
    """
    функция на вход принимает url и дирректорию куда скачать файл.
    Так как учебные планы обеих магистартур доступны по кнопке "Скачать учебный план", на сайтах ищем такую кнопку и дожидаемся скачивания файлов
    """

    options = webdriver.ChromeOptions()
    prefs = {"download.default_directory": download_dir}
    options.add_experimental_option("prefs", prefs)
    driver = webdriver.Chrome(options=options)
    driver.get(url)
    time.sleep(3)
    # Найти кнопку по тексту и кликнуть
    button = driver.find_element(By.XPATH, "//button[contains(text(), 'Скачать учебный план')]")
    button.click()
    time.sleep(5)  # Подождать загрузки
    driver.quit()



def extract_text_from_pdf(pdf_path):
    """
    После скачивания учедных планов их нужно распарсить, парсить буду при помощи PyMuPDF, для того чтобы извлечь текст из PDF
    """
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text


def return_curriculums():
    download_curriculum_pdf("https://abit.itmo.ru/program/master/ai", "./data")
    download_curriculum_pdf("https://abit.itmo.ru/program/master/ai_product", "./data")


    ai_text = extract_text_from_pdf('./data/10033-abit.pdf')
    ai_product_text = extract_text_from_pdf('./data/10130-abit.pdf')

    curriculums = {
        "AI": ai_text,
        "AI Product": ai_product_text
    }

    return curriculums






