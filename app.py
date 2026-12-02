import streamlit as st

# Настройка на страницата
st.set_page_config(page_title="Училищен Асистент", page_icon="🤖", layout="centered")

st.title("📚 Чатбот за уроци и оценки")
st.write("Здравей! Аз съм твоят виртуален асистент. Можеш да ме питаш за учебни материали, задачи или да провериш оценките си.")

# Инициализиране на историята на чата
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Здравей! Как мога да ти помогна днес? (Напиши например 'оценки' или 'урок по математика')"}
    ]

# Показване на съобщенията от историята
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Поле за въвеждане на съобщение от потребителя
if prompt := st.chat_input("Напиши съобщение..."):
    # Добавяне на потребителското съобщение към историята
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Логика за отговор на чатбота
    prompt_lower = prompt.lower()
    
    if "оценк" in prompt_lower:
        bot_response = "📊 **Вашите последни оценки:**\n- Математика: **5.50**\n- Български език и литература: **6.00**\n- История и цивилизации: **5.00**\n- Физика: **5.25**"
    elif "урок" in prompt_lower or "математик" in prompt_lower:
        bot_response = "📖 **Урок по математика (Квадратни уравнения):**\nФормулата за дискриминанта е $D = b^2 - 4ac$. Ако $D > 0$, уравнението има два реални корена. Искаш ли примерна задача?"
    elif "история" in prompt_lower:
        bot_response = "📜 **Урок по история:** Днес разглеждаме Първото българско царство и управлението на хан Крум."
    else:
        bot_response = f"Разбрах те! Зададе въпрос: *\"{prompt}\"*. Мога да ти помогна с уроци, разясняване на задачи или справка с оценки. Опитай да напишеш 'оценки' или 'урок'."

    # Показване и запазване на отговора на бота
    with st.chat_message("assistant"):
        st.markdown(bot_response)
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
