from google import genai
from dotenv import load_dotenv
import time
import json
load_dotenv(r"C:\Users\HP\.vscode\lecturelab\.env")



client = genai.Client()
link=input("paste the youtube link: ").strip()
prompt=f"""you are a study assistant and you are provided with a url{link} of a video and you have to 
summerizes that video in 3 lines,don't provide unnnecessary stuff only the study part is required and also 
provide the key points of that video in bullet points format """

def summary_prompt():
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
    return interaction.output_text
summary=summary_prompt()   




def flashcards_part():
    flashcards_prompt=f"""generate 5 flashcards based on the video summary{summary} ,like the flashcard must contain:question and the one line answer """
    flashcards_response=client.interactions.create(
       model="gemini-3.5-flash",
       input=flashcards_prompt,
       response_format={"type":"array","items":{"type":"object","properties":{"question":{"type":"string"},"answer":{"type":"string"}},
                        "required":["question","answer"]}}
       )
    flashcards=json.loads(flashcards_response.output_text)
    return flashcards
      

flashcards=flashcards_part()
print("  FLASHCARDS\n\n")

for card in flashcards:
    print("question: ",card["question"])
    input("press enter to revel the answer")
    print("answer: ",card["answer"])

def quiz_part():
    quiz_prompt=f"""generate 10 quiz questions with exactly  4 options(1,2,3,4,) from the summary{summary} with only one correct option,
    the option chosen should be the number (1.,2.,3.,4.) and the text """
    quiz_output=client.interactions.create(
        model="gemini-3.5-flash",
        input=quiz_prompt,
        response_format={
    "type": "array",
    "items": {
        "type": "object",
        "properties": {
            "question": {
                "type": "string"
            },
            "options": {
                "type": "array",
                "items": {
                    "type": "string"
                }  },
            "answer": {
                "type": "string"
            }
        },
        "required": [
            "question",
            "options",
            "answer"
        ]
    }
}
    ) 
    questions=json.loads(quiz_output.output_text)   
    return questions
questions=quiz_part()

print("  QUIZ \n\n")


for question in questions:
    print("question: ",question["question"])
    print("option: ",question["options"])
    chosen_option=input("enter correct option: ").lower()
    selected=chosen_option.split(".")
    correct_answer=question["answer"].split(".")
    
def validate_quiz():    
    count==0
    if selected==correct_answer:
        print("answer is correct")
        count=count+1
        
    else:
        print("wrong")

    print(f"score is {count}/10")
validate_quiz()
