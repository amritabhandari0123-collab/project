from youtube_transcript_api import YouTubeTranscriptApi
from pathlib import Path
import csv
import time

videos = [
    ("Karpathy LLMs", "7xTGNNLPyMI"),
    ("How LLMs Work", "5sLYAQS9sWQ"),
    ("AI Machine Learning and Generative AI", "qYNweeDHiyU"),
    ("Transformers", "ZXiruGOCn9s"),
    ("Context Windows", "-QVoIxEpFkM"),
    ("Hallucinations", "cfqtFvWOfg0"),
    ("AI Agents vs Business Rules", "i1ZmNUbRGD4"),
    ("Embeddings", "wgfSDrqYMJ4"),
    ("Vector Databases", "t9IDoenf-lo"),
    ("Retrieval Augmented Generation", "T-D1OfcDW1M"),
    ("Context vs Prompt Engineering", "vD0E3EUb8-8"),
    ("Tool Calling", "h8gMhXYAv1k"),
    ("MCP vs API", "7j1t3UZA1TY"),
    ("AI Agents", "F8NKVhkZZWI"),
    ("Business Workflows", "4Vg2aVtrX8k"),
    ("Agent Skills", "Lg-meK5IU8Q"),
    ("Memory", "BacJ6sEhqMo"),
    ("Reasoning Models", "enLbj0igyx4"),
    ("AI Stack", "RRKwmeyIc24"),
    ("Prompt Injection", "jrHRe9lSqqA"),
    ("Benchmarks", "kDY4TodQwbg"),
    ("LLM as a Judge", "trfUBIDeI1Y"),
    ("Explainable AI", "jFHPEQi55Ko"),
    ("Synthetic Data", "HIusawrGBN4"),
    ("Selecting AI Use Cases", "C1ecR-sIE1A")
]

folder = Path("knowledge_base/transcripts")
folder.mkdir(parents=True, exist_ok=True)

api = YouTubeTranscriptApi()

successful = 0

with open("knowledge_base/sources.csv", "w", newline="") as log:

    writer = csv.writer(log)
    writer.writerow(["Topic", "Source", "Status"])

    for number, (title, video_id) in enumerate(videos, 1):

        url = f"https://www.youtube.com/watch?v={video_id}"

        try:
            transcript = api.fetch(
                video_id,
                languages=["en", "en-US", "en-GB"]
            )

            filename = folder / f"{number:02d}_{title.replace(' ', '_')}.txt"

            with open(filename, "w", encoding="utf-8") as file:

                file.write(title + "\n")
                file.write(url + "\n\n")

                for item in transcript:
                    file.write(item.text + "\n")

            successful += 1
            writer.writerow([title, url, "Downloaded"])

            print(f"{number}/25 | Downloaded | {title}")

        except Exception as error:

            writer.writerow([title, url, type(error).__name__])

            print(f"{number}/25 | Failed | {title}")
            print(type(error).__name__)

        log.flush()
        time.sleep(2)

print(f"Completed: {successful}/25 transcripts")