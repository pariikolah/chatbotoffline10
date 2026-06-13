import streamlit as st
import time

prompt=st.chat_input('Enter your question')
if prompt:
    st.write(prompt)
message=st.chat_message('ai').write('how can i help you')
message2=st.chat_message('user').write('give me correct answer')
#with st.spinner('wait for generate answer...'):
 #   time.sleep(6)
#st.write('finish')    
count=0
#if st.button('Add'):
 #   count+=1
  #  st.write(f'count:{count}')
st.write(f'session_state: {st.session_state}')  
if 'counter' not in st.session_state:
    st.session_state['counter']=0
if st.button('Add'):
    st.session_state['counter'] +=1
    st.write(f'counter: {st.session_state['counter']}')    