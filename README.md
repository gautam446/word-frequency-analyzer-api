# Word Frequency Analyzer API

A FastAPI application that analyzes text and returns word frequency statistics.

## Features

- Count Total Words
- Count Unique Words
- Find Most Frequent Words
- Calculate Word Frequency
- JSON Response

## Technologies

- Python
- FastAPI
- Pydantic
- Collections Counter

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

## Endpoint

```text
POST /analyze
```

## Example Request

```json
{
    "text": "Python is great and Python is easy to learn"
}
```