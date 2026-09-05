from pathlib import Path
import base64
import requests
import time
import pyautogui, sys
import os
pyautogui.FAILSAFE = True

def encode_image_to_base64(image_path):
    """Convert an image file to base64 string."""
    return base64.b64encode(image_path.read_bytes()).decode('utf-8')

def get_answer(image_path):
    """Send image to local Llama API and get answer."""
    base64_image = encode_image_to_base64(image_path)
    
    payload = {
        "model": "qwen3.8",
        "stream": False,
        "messages": [
            {
                "role": "user",
                "content": (
                    "Understand what the question at the top of the picture is asking."
                    "Find the correct answer and color that is assoicated with the answer in the picture."
                    "Return only correct color that the answer to the question is associated with and nothing else"
                    "Do not describe the image or add extra text"
                ),
                "images": [base64_image]
            }
        ]
    }
    
    response = requests.post(
        "http://localhost:11434/api/chat",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    return response.json().get('message', {}).get('content', 'No text extracted')

def process_question():
    """Process the image and get an answer."""
    image_path = Path('question.png')
    print(f"\nProcessing {image_path}...")
    
    answer = get_answer(image_path)
    print("AI Answer:", answer)

    return answer

try:
    while True:
        #move to where answers are
        pyautogui.moveTo(1370, 350, duration=1)

        #wait 2 seconds
        print("wait")
        time.sleep(2)

        #test for red color, and if found
        if(pyautogui.pixelMatchesColor(1370, 350, (203, 0, 44), tolerance = 5)):
            print("Finding Answer...")

            #take screen shot
            new_image = pyautogui.screenshot('question.png', region=(0,0,1270, 1500))

            #process image and answer to correct color
            answer = process_question()


            #delete screenshot
            os.remove('question.png')

            #click corresponding color on right hand of screen
            if(('red' or 'Red') in answer):
                #click red
                print("clicking red")
                pyautogui.click(1600, 460)

            elif(('green' or 'Green') in answer):
                #click green
                print("clicking green")
                pyautogui.click(2200, 960)

            elif(('blue' or 'Blue') in answer):
                #click blue
                print("clicking blue")
                pyautogui.click(2190, 640)

            elif(('yellow' or 'Yellow') in answer):
                #click yellow
                print("clicking yellow")
                pyautogui.click(1600, 960)

            else:
                print("Could not find answer. AI is dumb today")

except KeyboardInterrupt:
    print("Killing program")
    os.remove('question.png')