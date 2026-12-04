import spacy

nlp = spacy.blank("en")
doc = nlp("Today it was great!")

for word in doc:
    print(word)

doc = nlp("I know one thing!")
for word in doc:
    print(word)

token = doc[1]
print(token)
print(token.text)


doc = nlp("Hello world !")
tokens = doc[0:2] # until 2
print(tokens.text)

doc = nlp("It costs 5$")

print(doc)
print("Tokens id:",[token.i for token in doc])
print("Tokens : ",[token for token in doc])
print("Token is alphabetic:",[token.is_alpha for token in doc])
print("Token is numeric:",[token.like_num for token in doc])
print("Token is punctuation:",[token.is_punct for token in doc])

doc = nlp("Batman came here at 19:00 ! The day of situation probably was monday.")

print(doc)
print([token for token in doc])
print([token.i for token in doc])
print([token.text for token in doc])
print([token.like_num for token in doc])
print([token.is_punct for token in doc])
