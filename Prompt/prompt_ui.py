from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate, load_prompt

load_dotenv()


st.header("Research tool")

paper_input = st.selectbox(
    "Select Research Paper Name",
    [
        "Attention Is All You Need",
        "BERT: Pre-training of Deep Bidirectional Transformers",
        "GPT-3: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis",
    ],
)

style_input = st.selectbox(
    "Select Explanation Style",
    ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"],
)

length_input = st.selectbox(
    "Select Explanation Length",
    [
        "Short (1-2 paragraphs)",
        "Medium (3-5 paragraphs)",
        "Long (detailed explanation)",
    ],
)

chatMode = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
# template
template = load_prompt("template.json")

# prompt = template.invoke( #invoke1
#     {
#         "paper_input": paper_input,
#         "style_input": style_input,
#         "length_input": length_input,
#     }
# )

# if st.button("Submit"):
#     result = chatMode.invoke(prompt) #invoke2
#     st.write(result.text)
#
#
# in above we are calling invoke twice, first to create the prompt and second to get the result from the model. We can combine these two steps into one by passing creating chain

if st.button("Submit"):
    chain = template | chatMode  # combining the prompt and model into a single chain
    result = chain.invoke(
        {
            "paper_input": paper_input,
            "style_input": style_input,
            "length_input": length_input,
        }
    )
    st.write(result.text)
