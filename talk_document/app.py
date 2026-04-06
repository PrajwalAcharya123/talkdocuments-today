# import streamlit as st
# from utils.document_loader import load_pdf, load_text, chunk_text
# from utils.embeddings import get_embeddings
# from utils.vector_store import VectorStore
# from utils.rag_pipeline import generate_answer

# st.title("📄 Talk with your Document (RAG App)")

# uploaded_file = st.file_uploader("Upload a PDF or TXT file", type=["pdf", "txt"])

# if uploaded_file:
#     if uploaded_file.type == "application/pdf":
#         text = load_pdf(uploaded_file)
#     else:
#         text = load_text(uploaded_file)

#     st.success("Document loaded successfully!")

#     chunks = chunk_text(text)

#     st.write(f"Total chunks: {len(chunks)}")

#     embeddings = get_embeddings(chunks)

#     vector_db = VectorStore()
#     vector_db.add(embeddings, chunks)

#     query = st.text_input("Ask a question:")

#     if query:
#         query_embedding = get_embeddings([query])[0]

#         results = vector_db.search(query_embedding, k=3)

#         context = "\n".join(results)

#         answer = generate_answer(context, query)

#         st.subheader("Answer:")
#         st.write(answer)


import streamlit as st
from utils.document_loader import load_pdf, load_text, chunk_text
from utils.embeddings import get_embeddings
from utils.vector_store import VectorStore
from utils.rag_pipeline import generate_answer

# Page config
st.set_page_config(page_title="Talk Document", page_icon="📄", layout="wide")

# Title
st.markdown("<h1 style='text-align: center;'>📄 Talk with your Document</h1>", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("⚙️ Settings")
top_k = st.sidebar.slider("Top K Results", 1, 5, 3)
show_chunks = st.sidebar.checkbox("Show Text Chunks")
clear_chat = st.sidebar.button("🧹 Clear Chat")

# Session state for chat
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if clear_chat:
    st.session_state.chat_history = []

# File uploader
uploaded_file = st.file_uploader("📂 Upload a PDF or TXT file", type=["pdf", "txt"])

if uploaded_file:
    with st.spinner("📖 Reading document..."):
        if uploaded_file.type == "application/pdf":
            text = load_pdf(uploaded_file)
        else:
            text = load_text(uploaded_file)

    st.success("✅ Document loaded successfully!")

    # Preview
    with st.expander("📄 Preview Document"):
        st.write(text[:1000] + "...")

    # Chunking
    chunks = chunk_text(text)

    st.info(f"📊 Total chunks created: {len(chunks)}")

    if show_chunks:
        with st.expander("🔍 View Chunks"):
            for i, chunk in enumerate(chunks[:10]):
                st.write(f"Chunk {i+1}: {chunk[:200]}...")

    # Embeddings
    with st.spinner("🧠 Generating embeddings..."):
        embeddings = get_embeddings(chunks)

    # Vector DB
    vector_db = VectorStore()
    vector_db.add(embeddings, chunks)

    st.success("✅ Vector database ready!")

    # Chat input
    query = st.chat_input("💬 Ask something about your document...")

    if query:
        st.session_state.chat_history.append(("user", query))

        with st.spinner("🔎 Searching & generating answer..."):
            query_embedding = get_embeddings([query])[0]
            results = vector_db.search(query_embedding, k=top_k)
            context = "\n".join(results)
            answer = generate_answer(context, query)

        st.session_state.chat_history.append(("assistant", answer))

    # Display chat
    for role, message in st.session_state.chat_history:
        with st.chat_message(role):
            st.write(message)

else:
    st.warning("👆 Please upload a document to start.")