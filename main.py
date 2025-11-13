import os
import google.generativeai as genai
from docx import Document
import numpy as np

# --- configure Gemini----
genai.configure(api_key='paste the api key here')
model = genai.GenerativeModel('model-2.5-flash')

# -- load all the doc
def load_doc(folder_doc):
    doc = {}
    for file in os.listdir(folder_doc):
        if file.endswith(".docx"):
            path = os.path.join(folder_doc,file)
            doc= Document(path)
            text="\n".join([p.text for p in doc.paragraphs])
            doc[file]=text
    return doc
