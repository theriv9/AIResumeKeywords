import streamlit as st
from dotenv import load_dotenv
import os
#from azure.ai.textanalytics import TextAnalyticsClient import TextAnalyticsClient
from azure.ai.textanalytics import TextAnalyticsClient
#from azure.core.credentials import AzureKeyCredential
from azure.core.credentials import AzureKeyCredential
load_dotenv()
st.title("Resume Keyword Extractor")
job_text = st.text_area("Paste job description:", height=200)
if st.button("Extract Keywords"):
    with st.spinner("Analyzing..."):
        # Setup client
        client = TextAnalyticsClient(
            endpoint=os.getenv("AZURE_LANGUAGE_ENDPOINT"),
            credential=AzureKeyCredential(os.getenv("AZURE_LANGUAGE_KEY"))
        )
        # Extract
        documents = [job_text]
        response = client.extract_key_phrases(documents=documents)
        keywords = response[0].key_phrases
        st.success("Top Keywords:")
        for kw in keywords:
            st.write(f"- {kw}")