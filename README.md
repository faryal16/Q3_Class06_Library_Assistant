# 📚 Library Assistant

A Python-based command-line library assistant that can search books, check availability, and provide library timings.  
It uses **dynamic instructions**, **input guardrails**, and **multiple tool handling** to interact with users in both **member** and **guest** modes.

---

## 🚀 Features
- **Dynamic Instructions** – Custom greeting based on whether the user provides a `member_id`.
- **Predefined & Custom Queries** – Choose to run a default set of queries or ask your own questions.
- **Parallel Tool Calls** – The agent can handle multiple actions in a single query.
- **Guardrails** – Blocks unrelated or restricted queries.
- **Rich Output** – Colored and formatted terminal messages for better readability.

---

## 🛠️ Tech Stack
- **Python 3.10+**
- **dotenv** – Load environment variables.
- **rich** – Pretty terminal output.
- **Custom Agents Framework** – Handles AI queries and tools.
- **Guardrails** – Prevents invalid inputs.
- **Custom Tools** – For book search, availability checking, and timings.

---

## 📂 Project Structure
```
├── main.py # Main program
├── my_tool.py # Custom tool functions (search_books, check_availability, get_library_timings)
├── input_guardrails.py # Guardrail function
├── .env # Environment variables
└── README.md # Documentation
```


---

## ⚙️ Setup

1️⃣ **Clone the repository**  
```bash
git clone https://github.com/faryal16/Q3_Class06_Library_Assistant-.git
cd Q3_Class06_Library_Assistant
```
2️⃣ **Create a virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3️⃣ **Install dependencies**

```bash
pip install -r requirements.txt
```

4️⃣ **Create .env file**

```env
API_KEY=your_api_key_here
```

## ▶️ Usage
Run the program:

```bash
uv run main.py
```

## 💡 Example Interaction
```sql

Enter your name: Junaid
Enter your member_ID: 12345

📚 Welcome to the Library System 📚
Library Timings: The library is open Monday to Friday from 9:00 AM to 7:00 PM...

 Do you want to continue? (yes/no) yes
----------------------------------------
 Hello Junaid, how can I assist you today? You are a member with ID 12345.
----------------------------------------

Choose query mode:
1 - Predefined queries
2 - Ask your own
Enter choice: 1

----------------------------------------
User: Search for Harry Potter, Check availability for Harry Potter
Assistant: 'Harry Potter' by J.K. Rowling is available in our catalog, and there are 5 copies currently available.
----------------------------------------
```

## 🧩 Query Modes
- Predefined Queries – Runs a built-in list of example searches.

- Custom Query – You can type your own request.

## 🛡️ Guardrails
Some queries (like unrelated topics) will trigger a guardrail and be rejected with an error message.

## 📌 Notes
- If no member_id is provided, the assistant works in guest mode and some features (like availability checks) may be limited.

- You can extend my_tool.py to integrate with real book databases or APIs.

## 📜 License
This project is for educational purposes.