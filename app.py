
import streamlit as st
from summarizer import summarize_text

# Page configuration
st.set_page_config(
    page_title="AI Text Summarizer",
    page_icon="📝",
    layout="centered"
)

# Application heading
st.title("📝 AI Text Summarizer")
st.write(
    "Summarize lengthy articles, documents, and text "
    "using Artificial Intelligence."
)

st.divider()

# Text input
st.subheader("Enter Your Text")

input_text = st.text_area(
    "Paste your text below:",
    height=250,
    placeholder="Enter or paste your article here..."
)

# Summary settings
st.subheader("Summary Settings")

summary_length = st.slider(
    "Choose summary length",
    min_value=60,
    max_value=180,
    value=130,
    step=10
)

st.caption(
    "A higher value allows the AI to generate a longer summary."
)

# Generate summary
if st.button("Generate Summary", type="primary"):

    if not input_text.strip():
        st.error("Please enter some text first.")

    elif len(input_text) > 12000:
        st.error(
            "Your input is too long. "
            "Please keep it below 12,000 characters."
        )

    elif len(input_text.split()) < 40:
        st.warning(
            "Please enter at least 40 words "
            "to generate a meaningful summary."
        )

    else:
        with st.spinner("AI is generating your summary..."):

            try:
                summary = summarize_text(
                    input_text,
                    max_length=summary_length,
                    min_length=30
                )

                st.success("Summary generated successfully!")

                st.subheader("Generated Summary")
                st.write(summary)

                # Display statistics
                st.divider()
                st.subheader("Text Statistics")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Original Words",
                        len(input_text.split())
                    )

                with col2:
                    st.metric(
                        "Summary Words",
                        len(summary.split())
                    )

            except Exception as error:
                st.error(f"An error occurred: {error}")

st.divider()

st.caption("Powered by Python, PyTorch, Hugging Face and Streamlit")
