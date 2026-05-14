import nltk 
from nltk.tokenize import word_tokenize, sent_tokenize 
# download required resources 
nltk.download('punkt_tab') 
# Sample text
text = """Hello there! This is a simple example.
NLTK is great for natural language processing.""" 
# 1. Sentence tokenization 
sentences = sent_tokenize(text) 
print("Sentence Tokenization:") 
print(sentences) 
print() 
# 2. Word tokenization 
words = word_tokenize(text) 
print("Word Tokenization:") 
print(words) 
print() 
# Character tokenization 
characters = list(text)
print("Character Tokenization:")
print(characters) 
# Bigram (n gram value is 2)  
from nltk.util import ngrams 
tokens = word_tokenize(text) 
bigrams = list(ngrams(tokens, 2)) 
print("bigrams Tokenization:2 ")
print(bigrams)    
# Trigram (n gram value is 3) 
trigrams = list(ngrams(tokens, 3)) 
print("trigrams Tokenization: 3")
print(trigrams) 