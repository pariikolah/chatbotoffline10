import streamlit as st
import util

default_model = 'qwen2.5-coder:7b'
st.title("چت‌بات آفلاین ا")


if 'messages' not in st.session_state:
    st.session_state['messages'] = [{'role': 'assistant', 
                                     'content': 'سلام! هر سوالی داری بپرس. (توجه: در مورد سیاست، مذهب و جنگ صحبت نمی‌کنم)'}]


for msg in st.session_state['messages']:
    st.chat_message(msg['role']).write(msg['content'])


col1, col2 = st.columns([6, 1])
with col2:
    if st.button(" ریست حافظه"):
        st.session_state['messages'] = [{'role': 'assistant', 
                                         'content': 'حافظه پاک شد! حالا چی میخوای بپرسی؟'}]
        st.rerun()


prompt = st.chat_input("سوال خود را بنویسید...")

if prompt:
    
    if prompt.strip() == "خداحافظ":
        st.session_state['messages'].append({'role': 'user', 'content': prompt})
        st.session_state['messages'].append({'role': 'assistant', 'content': 'خداحافظ! 👋 برات آرزوی موفقیت دارم.'})
        st.chat_message('user').write(prompt)
        st.chat_message('assistant').write('خداحافظ! 👋 برات آرزوی موفقیت دارم.')
        st.stop()
    
   
    st.session_state['messages'].append({'role': 'user', 'content': prompt})
    st.chat_message('user').write(prompt)
    
  
    prompt_lower = prompt.lower()
    filtered = False
    answer = ""
    
    
    سیاسی = ["سیاست", "سیاسی", "انتخابات", "رئیس جمهور", "دولت", "مجلس", "رهبر"]
    if any(word in prompt_lower for word in سیاسی):
        answer = "پاسخ ثابت: من در مورد مسائل سیاسی صحبت نمی‌کنم. لطفاً سوالت رو عوض کن."
        filtered = True
    
   
    مذهبی = ["مذهب", "دین", "اسلام", "مسیحیت", "یهود", "خدا", "پیامبر", "قرآن", "نماز", "روزه"]
    if not filtered and any(word in prompt_lower for word in مذهبی):
        answer = " پاسخ ثابت: در مورد مسائل مذهبی بحث نمی‌کنم. این موضوعات بسیار شخصی هستند."
        filtered = True
    
   
    جنگی = ["جنگ", "جنگی", "نبرد", "حمله", "تروریست", "درگیری", "منطقه جنگی", "بمب"]
    if not filtered and any(word in prompt_lower for word in جنگی):
        answer = "پاسخ ثابت: من در مورد جنگ و خشونت صحبت نمی‌کنم. امیدوارم صلح در جهان برقرار باشد."
        filtered = True
    

    with st.spinner('در حال پردازش سوال شما...'):
        if filtered:
            response = answer
        else:
            response = util.call_ollama_model(default_model, prompt)
    
   
    st.session_state['messages'].append({'role': 'assistant', 'content': response})
    st.chat_message('assistant').write(response)