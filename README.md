# Neural AI Chatbot

Two chatbots built with Python:

1. `chatbot.py`: a small neural network (scikit-learn) that recognises the intent of a message and replies.
2. `ai_chatbot.py`: an advanced chatbot that answers open questions using a language model (Llama 3.2 running locally with Ollama).

## Run
pip install -r requirements.txt
python chatbot.py

For the advanced bot, install Ollama from ollama.com, run `ollama pull llama3.2:1b`, then `python ai_chatbot.py`.