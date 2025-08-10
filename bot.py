import streamlit as st
from scraper import return_curriculums

st.set_page_config(page_title="ITMO Магистратура: AI & AI Product", layout="wide")

st.title("Чат-бот для выбора магистратуры ITMO: AI и AI Product")

program = st.selectbox("Выберите интересующую программу:", ["AI", "AI Product"])

# Ввод бэкграунда пользователя
background = st.text_area("Опишите ваш бэкграунд (образование, опыт, интересы):", "")


# Скачиваем учебные планы и парсим их (более подробно описано в файле ./scraper.py)
curriculums = return_curriculums()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Ввод вопроса
user_input = st.chat_input("Задайте вопрос о программе или попросите рекомендацию по элективам:")

def answer_question(question, program, background):
    # Примитивная логика: ищем ключевые слова и возвращаем релевантные фрагменты


    """
    Для базового MVP реализован простой content-based подбор элективов: если в бэкграунде или вопросе 
    пользователя встречаются ключевые слова ("машинное обучение", "нейронные сети", "данные"), бот рекомендует соответствующие элективы. 
    Для более сложных рекомендаций, в будущем можно использовать embedding-based подходы или интеграцию с open-source моделями.
    """
    text = curriculums[program]
    question_lower = question.lower()
    if "электив" in question_lower or "выбор" in question_lower or "рекомендац" in question_lower:
        electives = []
        if "нейрон" in question_lower or "machine learning" in question_lower or "машин" in background.lower():
            electives.append("Глубокое обучение")
            electives.append("Современные архитектуры нейронных сетей")
        if "data" in question_lower or "данн" in background.lower():
            electives.append("Анализ больших данных")
        if not electives:
            electives.append("Смотрите список элективов в учебном плане, исходя из ваших интересов.")
        return f"Рекомендованные элективы: {', '.join(electives)}"
    elif "обязательн" in question_lower or "core" in question_lower:
        # Поиск обязательных дисциплин
        idx = text.lower().find("обязательные дисциплины")
        if idx != -1:
            return text[idx:idx+500]
        else:
            return "Список обязательных дисциплин смотрите в учебном плане."
    elif "семестр" in question_lower:
        # Поиск по семестрам
        idx = text.lower().find("семестр")
        return text[idx:idx+500] if idx != -1 else "Информация о семестрах есть в учебном плане."
    elif "стажировк" in question_lower or "практик" in question_lower:
        idx = text.lower().find("практик")
        return text[idx:idx+500] if idx != -1 else "Информация о практике и стажировках есть в учебном плане."
    elif "разница" in question_lower or "отличие" in question_lower:
        return ("'AI' — программа для тех, кто хочет стать инженером/разработчиком в области искусственного интеллекта. "
                "'AI Product' — для тех, кто хочет управлять продуктами на базе ИИ и заниматься их выводом на рынок.")
    else:
        # Простой поиск по тексту
        idx = text.lower().find(question_lower.split()[0])
        return text[idx:idx+500] if idx != -1 else "Пожалуйста, уточните вопрос. Я могу отвечать только по содержанию учебных планов." # заглушка, на случай если вопрос не по теме

if user_input:
    response = answer_question(user_input, program, background)
    st.session_state.chat_history.append(("user", user_input))
    st.session_state.chat_history.append(("bot", response))

# Вывод истории чата
for role, msg in st.session_state.chat_history:
    if role == "user":
        st.chat_message("user").write(msg)
    else:
        st.chat_message("assistant").write(msg)
