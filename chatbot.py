import sys
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --- Python 3.14 Compatibility Bridge ---
# This ensures the bot runs smoothly on the newest version of Python
try:
    import legacy_cgi as cgi
    sys.modules['cgi'] = cgi
except ImportError:
    pass

# --- 1. The Knowledge Base ---
# You can add any topic here (Question: Answer)
faq_data = {
    "hello": "Hi! I am your AI assistant. I can help with internship info or general facts.",
    "how are you?": "I'm functioning perfectly! Ready to help you with your CodeAlpha tasks.",
    "help": "I can talk about: CodeAlpha, submissions, deadlines, certificates, AI, and Python.",
    
    # Internship Specifics
    "what is codealpha?": "CodeAlpha is an organization providing remote internship opportunities for students.",
    "submission process": "To submit: 1. Upload to GitHub. 2. Post demo on LinkedIn. 3. Fill the official form.",
    "deadline": "Please check your offer letter for the specific deadline of your batch.",
    "certificates": "Certificates are QR-verified and issued after successful task submission.",
    
    # General Knowledge
    "what is ai?": "Artificial Intelligence is the simulation of human intelligence by machines.",
    "python": "Python is a powerful programming language used for AI, Data Science, and Web Apps.",
    "afit": "The Air Force Institute of Technology is a premier institution for technical education."
}

# --- 2. AI Processing Setup ---
questions = list(faq_data.keys())
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(questions)

# --- 3. The Interaction Loop ---
print("\n" + "="*40)
print("  🤖 SMART AI FAQ CHATBOT ACTIVE  ")
print("  (Type 'help' for topics or 'exit' to quit)")
print("="*40 + "\n")

while True:
    user_query = input("You: ").lower().strip()
    
    # Exit condition
    if user_query in ['exit', 'quit', 'stop']:
        print("Bot: Goodbye! Good luck with your internship.")
        break
    
    # Process the query using AI matching
    query_vec = vectorizer.transform([user_query])
    similarity = cosine_similarity(query_vec, tfidf_matrix)
    
    # Get the best match
    best_match_idx = similarity.argmax()
    confidence_score = similarity[0][best_match_idx]

    # Matching Logic
    if user_query == "help":
        print(f"Bot: You can ask me about: {', '.join(questions)}\n")
    elif confidence_score > 0.25:  # Lowered threshold for better matching
        print(f"Bot: {faq_data[questions[best_match_idx]]}\n")
    else:
        print("Bot: I'm not sure about that yet. Try asking 'help' to see what I know.\n")