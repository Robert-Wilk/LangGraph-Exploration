import streamlit as st
from langchain_core.messages import HumanMessage
import graph

@st.cache_resource
def get_graph():
    return graph.build_graph()

workflow = get_graph()

# initialize session state on first run
if 'messages' not in st.session_state:
    st.session_state.messages = []

if 'thread_id' not in st.session_state:
    st.session_state.thread_id = 'user_001'

# render existing conversation history
for message in st.session_state.messages:
    with st.chat_message(message['role']):
        st.write(message['content'])

# handle new input
user_input = st.chat_input('Ask something...')

if user_input:
    # show user message immediately
    with st.chat_message('user'):
        st.write(user_input)

    # store user message
    st.session_state.messages.append({
        'role': 'user',
        'content': user_input
    })

    # invoke graph
    result = workflow.invoke({
        'user_input': user_input,
        'messages': [HumanMessage(content=user_input)]
    })

    # show and store assistant response
    with st.chat_message('assistant'):
        st.write(result['final_response'])

    st.session_state.messages.append({
        'role': 'assistant',
        'content': result['final_response']
    })


