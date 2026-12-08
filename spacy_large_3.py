import spacy

nlp = spacy.load("en_core_web_md")

doc_1 = nlp("I love pizza")
doc_2 = nlp("I love fast food")

print(doc_1,doc_2)

print(doc_1.similarity(doc_2))
print(doc_2.similarity(doc_1))

doc = nlp("I like pizza and pasta")
token1 = doc[2]
token2 = doc[4] 
print(token1,token2)
print(token1.similarity(token2))
print(token2.similarity(token1))

doc = nlp("I like pizza")
token = nlp("soup")[0]

print(doc,doc.similarity(token))

span = nlp("I like pasta and pizza")
doc = nlp("Mcdonals sells burger")
print(span.similarity(doc))


doc = nlp("I love banana")
print(doc[2].vector)