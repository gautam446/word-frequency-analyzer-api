from fastapi import FastAPI
from pydantic import BaseModel
from collections import Counter
import re

app = FastAPI()


class TextData(BaseModel):
    text: str


@app.get("/")
def home():
    return {
        "message": "Word Frequency Analyzer API Running"
    }


@app.post("/analyze")
def analyze_text(data: TextData):

    words = re.findall(
        r"\b\w+\b",
        data.text.lower()
    )

    word_count = Counter(words)

    most_common = word_count.most_common(5)

    return {
        "total_words": len(words),
        "unique_words": len(word_count),
        "most_frequent_words": [
            {
                "word": word,
                "count": count
            }
            for word, count in most_common
        ],
        "word_frequency": dict(word_count)
    }