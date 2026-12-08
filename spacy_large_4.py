from spacy.matcher import Matcher,PhraseMatcher
import spacy


nlp = spacy.blank("en")
matcher = Matcher(nlp.vocab)

pattern = [{"TEXT":"Besiktas"}]
matcher.add("Team",[pattern])

doc = nlp("Besiktas defeated the opponent")

matches = matcher(doc)

for match_id,start,end in matches:
    print(doc[start:end])

matcher = PhraseMatcher(nlp.vocab)
pattern = nlp("Golden Retriever")
matcher.add("Dog",[pattern])

doc = nlp("I have a Golden Retriever")
matches = matcher(doc)

for match_id,start,end in matches:
    print(doc[start:end])
