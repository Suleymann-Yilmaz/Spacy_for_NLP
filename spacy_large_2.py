import spacy
from spacy.tokens import Doc,Span

nlp = spacy.blank("en")

words = ["Hello","world",":"]
spaces = [True,False,False]

doc = Doc(vocab = nlp.vocab,words = words,spaces=spaces)
span = Span(doc,0,2)
span_with_label = Span(doc,0,2,label = "Greetings")
doc.ents = [span_with_label]
print(doc)
print(span)
print(span_with_label)


words_2 = ["Hello","!","I","am","Bruce"]
spaces_2 = [False,True,True,True,True]

doc = Doc(nlp.vocab,words = words_2,spaces=spaces_2)
print(doc.text)