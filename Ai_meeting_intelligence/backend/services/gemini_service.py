from google import genai
from dotenv import load_dotenv
import os
import time

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_summary(transcript):

    prompt = f"""
You are an AI Meeting Assistant.

Analyze the following meeting transcript.

Return the output in this format:

## Meeting Summary
Give a short summary of the meeting.

## Action Items
- Item 1
- Item 2

## Key Decisions
- Decision 1
- Decision 2

Transcript:

{transcript}
"""

    retries = 3

    for attempt in range(retries):
        try:
            response = client.models.generate_content(
                model="gemini-3.1-flash-lite",
                contents=prompt
            )

            return response.text

        except Exception as e:
            print(f"\nGemini Error (Attempt {attempt + 1}): {e}")

            # Wait longer before retrying
            if attempt < retries - 1:
                wait_time = 10
                print(f"Retrying in {wait_time} seconds...\n")
                time.sleep(wait_time)
            else:
                return f"""
Meeting transcript generated successfully.

⚠ AI Summary could not be generated.

Reason:
{e}

Please try again later.
"""