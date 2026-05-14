from transformers import AutoTokenizer 
# Load tokenizer 
tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased") 
text = "unhappy is powerful. trans is good" 
# Tokenize  
tokens = tokenizer.tokenize(text) 
print(tokens) 