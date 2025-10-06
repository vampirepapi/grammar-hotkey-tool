import google.generativeai as genai
import pyperclip
import keyboard
import time
import pyautogui

# 🔑 Configure Gemini
genai.configure(api_key="Your API Key")
model = genai.GenerativeModel("gemini-2.5-flash")


def correct_grammar():
    try:
        # Copy selected text
        keyboard.press_and_release("ctrl+c")
        time.sleep(0.05)  # wait for clipboard
        text = pyperclip.paste()

        if not text.strip():
            print("⚠️ No text selected!")
            return

        print(f"👉 Original: {text}")

        # Send to Gemini
        response = model.generate_content(
            f"Correct the grammar and spelling of the following text. "
            f"Do not change its meaning or style. "
            f"Return only one corrected version as plain text, no explanations, no options.\n\n{text}"
        )

        corrected = response.text.strip()

        # Replace clipboard with corrected text
        pyperclip.copy(corrected)

        # Paste corrected text
        keyboard.press_and_release("ctrl+v")

        print(f"✅ Corrected: {corrected}")

    except Exception as e:
        print(f"❌ Error: {e}")


# Register hotkey: Ctrl+Alt+G
keyboard.add_hotkey("ctrl+alt+h", correct_grammar)

print("✨ Grammar correction tool running... Press Ctrl+Alt+G after selecting text.")
keyboard.wait()  # keeps script running
