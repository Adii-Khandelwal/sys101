#!/usr/bin/env python3
"""Self-check for ste_review.py: bad text must trigger each rule, clean text must trigger none of the errors."""
import json, os, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from ste_review import review

BAD = ("The cache can't hold every entry; it would be utilized prior to the write. "
       "The server has changed the key, and the entry is deleted by the cache. "
       "The cache stores one very long sentence that keeps going with many more words than a reader can hold in mind at one time, so it is too long.")
GOOD = "The server reads the cache. If the entry is missing, the server reads the database."

def run(text):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump({"title": "T", "glossary": [], "summary": {"points": [text]}}, f)
    try:
        return {x["rule"] for x in review(f.name, None)[0]}
    finally:
        os.unlink(f.name)

bad, good = run(BAD), run(GOOD)
missing = {"CONTRACT", "PUNCT", "MODAL", "WORD", "PERFECT", "PASSIVE", "LEN"} - bad
assert not missing, f"engine missed {missing}"
assert not (good & {"LEN", "CONTRACT", "PUNCT", "WORD"}), f"false error on clean text: {good}"
print("ste_review self-check passed")
