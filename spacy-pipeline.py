import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("She ate the pizza")

for token in doc:
    print(token.text,token.pos_) # pos represents the kind of the word like eat is a verb.


for token in doc:
    print(token.text,token.pos_,token.dep_,token.head.text)


doc = nlp("The first Apple phone was created by Steve Jobs in 1980.")

for token in doc.ents: # ents represents the entity
    print(token.text,token.label_)

print(spacy.explain("DET"))
print(spacy.explain("PRON"))
print(spacy.explain("DATE"))