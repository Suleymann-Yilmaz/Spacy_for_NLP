import spacy
from spacy.matcher import Matcher

nlp = spacy.load("en_core_web_sm")

matcher = Matcher(nlp.vocab)
pattern = [{"TEXT": "iPhone"}, {"TEXT": "X"}]
matcher.add("IPHONE_PATTERN", [pattern])

doc = nlp("Upcoming iPhone X release date leaked")

matches = matcher(doc)

for match_id, start, end in matches:
    matched_span = doc[start:end]
    print(matched_span.text)


new_pattern = [{"TEXT":"Bursa"},{"TEXT":"Beledıye"}]
matcher.add("Bursa_Beledıye",[new_pattern])

doc = nlp("Bursa Beledıye defeated the other team!")
matches = matcher(doc)

for match_id,start,end in matches:
    matched_span = doc[start:end]
    print(matched_span)


new_pattern = [{"IS_DIGIT":True},{"LOWER":"fifa"},{"LOWER":"cup"},{"IS_PUNCT":True}]
matcher.add("SENTENCE",[new_pattern])

doc = nlp("2018 FIFA World Cup: France won!")
matches = matcher(doc)

for match_id,start,end in matches:
    matches = doc[start:end]
    print(matches)


pattern = [{"LEMMA":"love","POS":"VERB"},
           {"POS":"NOUN"}]

matcher.add("verb_noun",[pattern])

doc = nlp("I loved dogs but now I love cats more!")

matches = matcher(doc)

print(matches)
for match_id,start,end in matches:
    matches = doc[start:end]
    print(matches)


pattern = [{"POS":"VERB"},
           {"POS":"DET","OP":"*"},
           {"POS":"NOUN"}]

doc = nlp("I bought a smartphone. Now I'm buying apps.")

matcher.add("pattern",[pattern])
matches = matcher(doc)

for match_id,start,end in matches:
    print(doc[start:end])