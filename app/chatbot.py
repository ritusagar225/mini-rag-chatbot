import streamlit as st
from rag_pipeline import generate_answer

st.set_page_config(page_title="Mini RAG Assistant")

st.title("🏗️ Mini RAG Construction Assistant")

st.write("Ask questions about construction policies, pricing, and project management.")

# Chat history
if "history" not in st.session_state:
    st.session_state.history = []

query = st.text_input("Ask your question:")

if query:
    with st.spinner("Searching documents and generating answer..."):
        context, answer, sources = generate_answer(query)

    # Store conversation
    st.session_state.history.append((query, answer, context, sources))

# Display chat history
for q, a, c, s in reversed(st.session_state.history):

    st.markdown(f"**🧑 Question:** {q}")

    st.markdown(f"**🤖 Answer:** {a}")

    # Show sources
    st.markdown("**📄 Sources:**")
    for src in s:
        st.write(f"- {src}")

    # Expandable context
    with st.expander("🔍 Retrieved Context"):
        st.write(c)

    st.divider()