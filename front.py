import streamlit as st
import requests


api_url = 'http://127.0.0.1:9002/predict'


st.title('Telecom')

tenure = st.number_input('Срок пребывания клиента в месяцах', min_value=0)
month = st.number_input('Месячный платеж', min_value=0)
total = st.number_input('Общая сумма платежей', min_value=0)
contract = st.selectbox('Тип контракта', ['Month-to-month', 'One year', 'Two year'])
service = st.selectbox('Тип интернет-услуги', ['DSL', 'Fiber optic', 'No'])
security = st.selectbox('Наличие онлайн-защиты', ['Yes', 'No', 'No internet service'])
support = st.selectbox('Наличие техподдержки', ['Yes', 'No', 'No internet service'])



telecom_data = {
    'tenure': tenure,
    'MonthlyCharges': month,
    'TotalCharges': total,
    'Contract': contract,
    'InternetService': service,
    'OnlineSecurity': security,
    'TechSupport': support
}



if st.button('Предсказать'):
    try:
        answer = requests.post(api_url, json=telecom_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f'Result: {result.get('Telecom')}')
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось соединиться с API')