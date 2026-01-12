import nltk
import re
import string  
# Download required NLTK resources (run once)
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

#input text
text = ("My name is NNH. My name is NNH."
         "My email is nnh887@gmail.com "
         "I am in class LA2302. ")
print("Original Text:\n", text)
print("-" *60)

tokens = word_tokenize(text)
print("TOKENS:\m", tokens)
print("-"*60)

#Lowercasing
lower_tokens = [token.lower() for token in tokens]
print("LOWERCASED TOKENS:\n", lower_tokens)
print("-" * 60)

#Stopped Removal
stop_words = set(stopwords.words('english'))
filtered_tokens = [token for token in lower_tokens if token not in stop_words]
print("FILTERED TOKENS (STOPWORDS REMOVED):\n", filtered_tokens)