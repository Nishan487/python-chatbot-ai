# import pyautogui

# while True:
#    a= pyautogui.position()
#    print(a)




import pyautogui
import time
import pyperclip  # make sure to install with: pip install pyperclip
import google.generativeai as genai

genai.configure(api_key="AIzaSyDG7qmes96ddTsEqCeMklA_xF1EHYIa-Mk")
model = genai.GenerativeModel("gemini-1.5-flash")
# Small delay so you can switch to the correct screen
time.sleep(3)

# Step 1: Click on the icon
pyautogui.click(592, 22)
time.sleep(2)  # wait for app to open

# Step 2: Drag to select text
pyautogui.moveTo(410, 196)
pyautogui.dragTo(408, 945, duration=1, button='left')

# Step 3: Copy the selected text (Ctrl+C)
pyautogui.hotkey("ctrl", "c")
pyautogui.click(482,496)
time.sleep(0.5)

# Step 4: Get text from clipboard
chathistory = pyperclip.paste()

print("Copied text:",chathistory)

response = model.generate_content(
    f"You are Nishan, and u know English langauge also u are a coder too. Analyze the following chat history and reply like Nishan would:\n\n{chathistory}"
)
print(response.text)


# Step 5: Click on the input box
pyautogui.click(660, 978)
time.sleep(0.5)
# Step 6: Type the response
pyperclip.copy(response.text)
pyautogui.hotkey("ctrl", "v")
time.sleep(0.5)
# Step 7: Press Enter to send
pyautogui.press("enter")
