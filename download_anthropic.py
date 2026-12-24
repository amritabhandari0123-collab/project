import requests
from bs4 import BeautifulSoup
from pathlib import Path
import time

base = "https://academy.claude.com/courses/ai-capabilities-and-limitations/"

lessons = [
    "intro-to-ai-capabilities-and-limitations",
    "what-we-mean-by-ai",
    "how-ai-gets-its-character",
    "next-token-prediction",
    "try-it-out",
    "knowledge",
    "try-it-out-31vzkl2dgi907",
    "working-memory",
    "try-it-out-q7hdjm9twcbt",
    "steerability",
    "try-it-out-y02xgkpa6wa7",
    "when-properties-collide",
    "next-steps"
]

folder = Path("knowledge_base/anthropic")
folder.mkdir(parents=True, exist_ok=True)

successful = 0

for number, lesson in enumerate(lessons, 1):

    url = base + lesson

    try:

        response = requests.get(url, timeout=30)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup([
            "script", "style", "nav", "footer", "header"
        ]):
            tag.decompose()

        content = soup.find("main") or soup.find("article") or soup.body

        text = content.get_text("\n", strip=True)

        if len(text) < 500:
            raise ValueError("Insufficient reading content")

        filename = folder / f"{number:02d}_{lesson}.txt"

        filename.write_text(
            url + "\n\n" + text,
            encoding="utf-8"
        )

        successful += 1
        print(f"{number}/13 | Downloaded | {lesson}")

    except Exception as error:

        print(f"{number}/13 | Failed | {lesson}")
        print(error)

    time.sleep(1)

print(f"Completed: {successful}/13 lessons")