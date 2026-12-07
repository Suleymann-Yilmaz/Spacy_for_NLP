import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("I love coffee")

nlp.vocab.strings.add("coffee")
coffee_hash = nlp.vocab.strings["coffee"]
coffee_string = nlp.vocab.strings[coffee_hash]


print(nlp.vocab.strings["coffee"])
print(nlp.vocab.strings["3197928453018144401"])

lexeme = nlp.vocab["love"]

print(lexeme.orth,lexeme.text,lexeme.is_alpha)


# example 

nlp = spacy.blank("en")

doc = nlp("I love a cat")

hash_cat = nlp.vocab.strings["cat"]

print(f"The hash of the cat is {nlp.vocab.strings["cat"]}")
print(f"the hash of the cat returns to {nlp.vocab.strings[hash_cat]}")


nlp_de = spacy.blank("de")
hash_en = nlp.vocab.strings["bowie"]
hash_de = nlp.vocab.strings["bowie"]

print(hash_en,hash_de)