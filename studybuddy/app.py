
import streamlit as st
from studybuddy.rag import rag_chain
from langchain_core.messages import HumanMessage
from studybuddy.chat import chat
from studybuddy.chains import study_chain, make_flashcards, summarise_chain
st.set_page_config(page_title="StudyBuddy", page_icon="📚")

st.title("📚 StudyBuddy")
st.write("Your friendly AI study assistant!")

# Initialize chat history
if "history" not in st.session_state:
    st.session_state.history = []

# Sidebar
st.sidebar.title("Study Tools")

topic = st.sidebar.text_input("Enter a study topic")
st.sidebar.subheader("📚 Ask My Notes")

notes_question = st.sidebar.text_input(
    "Ask a question from your documents"
)

if st.sidebar.button("Ask my notes"):
    if notes_question:
        with st.spinner("Searching your notes..."):
            answer = rag_chain.invoke(notes_question)

        st.subheader("📖 Answer from your Notes")
        st.write(answer)

        with st.expander("📂 View Sources and References"):
    if "I don't know from these notes." not in answer:
        st.write(answer)
    else:
        st.write("No relevant source found in your notes.")
    else:
        st.sidebar.warning("Please enter a question.")

if st.sidebar.button("Explain"):
    if topic:
        with st.spinner("Preparing explanation..."):
            result = study_chain.invoke({
                "topic": topic,
                "level": "beginner"
            })
        st.subheader("📖 Explanation")
        st.write(result)
    else:
        st.sidebar.warning("Please enter a topic.")

if st.sidebar.button("Flashcards"):
    if topic:
        with st.spinner("Creating flashcards..."):
            result = make_flashcards(topic)

        st.subheader("📝 Flashcards")

        for i, card in enumerate(result.cards, start=1):
            with st.expander(f"Flashcard {i}: {card.question}"):
                st.write(card.answer)
    else:
        st.sidebar.warning("Please enter a topic.")
if st.sidebar.button("Summarise my notes"):
    with st.spinner("Summarising your notes..."):
        result = summarise_chain.invoke({"folder": "data"})

    st.subheader("📚 Notes Summary")
    st.write(result)
# Display chat history
for message in st.session_state.history:
    if message.type == "human":
        role = "user"
    elif message.type == "ai":
        role = "assistant"
    else:
        continue

    with st.chat_message(role):
        st.write(message.content)

# Chat input
if prompt := st.chat_input("Ask me anything you are studying"):
    with st.chat_message("user"):
        st.write(prompt)

    with st.spinner("StudyBuddy is thinking..."):
        reply, st.session_state.history = chat(
            st.session_state.history,
            prompt
        )

    with st.chat_message("assistant"):
        st.write(reply)
