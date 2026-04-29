import streamlit as st
from googletrans import Translator, LANGUAGES

# Initialize Translator
translator = Translator()

st.set_page_config(page_title="AI Translator", page_icon="🌐")

# Title and Branding
st.title("🌐 Language Translation Tool")
st.markdown("---")

# Input Section
text = st.text_area("Enter text to translate:", placeholder="Type something here...", height=150)

# Language Selection with Search
# Note: st.selectbox allows users to type and search automatically!
language_list = [lang.capitalize() for lang in LANGUAGES.values()]
target_lang = st.selectbox("Search and Select Target Language:", language_list)

if st.button("Translate Now", use_container_width=True):
    if text:
        # Convert back to lowercase to match the library's dictionary
        dest_code = [code for code, lang in LANGUAGES.items() if lang == target_lang.lower()][0]
        
        try:
            result = translator.translate(text, dest=dest_code)
            
            # Display Result in a nice box
            st.success(f"**Translated:** {result.text}")
            
            # Bonus Feature: Copy Button (makes your project stand out!)
            st.code(result.text, language="") 
            st.info("💡 You can copy the translated text from the box above.")
            
        except Exception as e:
            st.error("Connection Error. Please check your internet and try again.")
    else:
        st.error("Please enter some text first.")

st.markdown("---")
st.caption("Developed by SI Abolarin | CodeAlpha AI Internship Task 1")