from google import genai
from dotenv import load_dotenv
import time
import json
load_dotenv(r"C:\Users\HP\.vscode\lecturelab\.env")



client = genai.Client()
link=input("paste the youtube link: ").strip()
prompt=f"""you are a study assistant and you are provided with a url{link} of a video and you have to 
summerizes that video in paragraph format and also 
provide the key points of that video in bullet points format """


interaction = client.interactions.create(
    model="gemini-3.5-flash",
      input=[
        {"type": "text", "text": prompt},
        {
            "type": "video",
            "uri": link
        }
    ]
)
print("here is the summary of the video: \n \n ",interaction.output_text)
summary=interaction.output_text
flashcards_prompt=f"""generate 5 flashcards based on the video summary{summary} ,like the flashcard must contain:question and the answer """
flashcards_response=client.interactions.create(
       model="gemini-3.5-flash",
       input=flashcards_prompt
      )
flashcards=json.loads(flashcards_response.output_text)

for card in flashcards:
            print("question: ",card["question"])
            input("press enter to revel the answer")
            print("answer: ",card["answer"])