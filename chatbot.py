import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neural_network import MLPClassifier

# intent: (example messages, replies)
data = {
    "greeting": (["hi", "hello", "hey", "hey there", "good morning", "good evening", "hii", "how are you"],
                 ["Hello!", "Hi, how can I help?"]),
    "name": (["what is your name", "who are you", "your name please", "tell me your name",
              "what are you called", "are you a bot", "introduce yourself"],
             ["I am NeuralBot."]),
    "abilities": (["what can you do", "what will you do", "how can you help me", "what do you do",
                   "what are you doing", "your features", "help me"],
                  ["I can chat about greetings, Python and Java."]),
    "plan": (["what is your next plan", "what did you decide", "future plan", "what next",
              "what are your plans", "next step"],
             ["My next plan is to learn more topics!"]),
    "python": (["what is python", "tell me about python", "is python easy", "python is easy or not",
                "explain python", "python programming", "why learn python"],
               ["Python is a beginner-friendly programming language."]),
    "java": (["what is java", "tell me about java", "about java programming", "is java easy",
              "explain java", "java language", "why learn java"],
             ["Java is a popular object-oriented programming language."]),
    "bye": (["bye", "goodbye", "see you later", "see you", "good night", "talk to you later", "exit"],
            ["Goodbye!"]),
}

texts, labels = [], []
for intent, (examples, _) in data.items():
    texts += examples
    labels += [intent] * len(examples)

vectorizer = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4))
X = vectorizer.fit_transform(texts)

model = MLPClassifier(hidden_layer_sizes=(16,), max_iter=2000, random_state=1)
model.fit(X, labels)

print("Bot: Type 'quit' to exit.")
while True:
    msg = input("You: ").lower().strip()
    if msg == "quit":
        break
    probs = model.predict_proba(vectorizer.transform([msg]))[0]
    if probs.max() < 0.6:
        print("Bot: Sorry, I don't understand yet.")
        continue
    intent = model.classes_[probs.argmax()]
    print("Bot:", random.choice(data[intent][1]))