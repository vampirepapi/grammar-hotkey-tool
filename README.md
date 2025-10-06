# ✨ Grammar Hotkey Tool

A lightweight, cross-platform utility to correct grammar instantly using the **Google Gemini API**.
Select text anywhere → Press `Ctrl+Alt+G` → Get corrected grammar inline.

---

## 🚀 Features

-   **Cross-platform:** Works on Windows, macOS, and Linux.
-   **Works Everywhere:** Use it in any application (browser, Word, Notepad, VSCode, etc.).
-   **Powered by Gemini:** Leverages the `gemini-1.5-flash` model for fast and accurate corrections.
-   **Lightweight:** No GUI needed, runs silently in the background.
-   **Open-source:** Free to use and modify.

---

## 📦 Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/grammar-hotkey-tool.git](https://github.com/YOUR_USERNAME/grammar-hotkey-tool.git)
    cd grammar-hotkey-tool
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set your Gemini API Key:**
    Open the `grammar_tool.py` file and replace `"YOUR_GEMINI_API_KEY"` with your actual key.
    ```python
    # In grammar_tool.py
    genai.configure(api_key="YOUR_GEMINI_API_KEY")
    ```

---

## ▶️ Usage

1.  **Run the script:**
    ```bash
    python grammar_tool.py
    ```
    The script will now be listening for the hotkey in the background.

2.  **Select some text** in any application.

3.  **Press `Ctrl+Alt+G`**.

4.  The selected text will be instantly replaced with the corrected grammar.

### Example

**Before:**
> I goes to park yesterday

**After pressing the hotkey:**
> I went to the park yesterday

---

## 🔧 Notes

-   On macOS and Linux, you may need to grant accessibility permissions to your terminal or code editor to allow the script to simulate keyboard actions.
-   You can change the hotkey combination (e.g., to `ctrl+shift+g`) by editing the script.

---

## 📜 License

This project is licensed under the MIT License. 