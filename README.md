# 🤖 PromptPilot AI Assistant

PromptPilot is a simple AI-powered assistant built using Streamlit, LangChain, and OpenAI GPT-4o-mini. The project demonstrates prompt engineering techniques by providing multiple prompt styles for different AI tasks.

## Features

### 1. Question Answering

Answer user questions using different prompt styles:

* Beginner Friendly
* Detailed Explanation
* Quick Facts

### 2. Text Summarization

Generate summaries in different formats:

* Short Summary
* Bullet Points
* Key Takeaways

### 3. Content Generation

Create different types of content:

* Story Generator
* Blog Writer
* Startup Idea Generator

### 4. Feedback Collection

Users can provide feedback on generated responses using Helpful and Not Helpful buttons. Feedback is stored in a CSV file for analysis.

---

## Tech Stack

* Python
* Streamlit
* LangChain
* OpenAI GPT-4o-mini
* Pandas

---

## Project Structure

```text
PromptPilot/
│
├── app.py
├── main.py
├── .env
├── requirements.txt
│
├── prompts/
│   ├── qa_prompt.py
│   ├── summary_prompt.py
│   └── content_prompt.py
│
├── utils/
│   └── feedback.py
│
└── data/
    └── feedback.csv
```

---

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd PromptPilot
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Add OpenAI API Key

Create a `.env` file in the project root and add:

```env
OPENAI_API_KEY=your_openai_api_key
```

### 6. Run the Application

```bash
streamlit run app.py
```

---

## How It Works

1. Select a function from the dropdown menu.
2. Choose a prompt style.
3. Enter your text or query.
4. Click **Generate Response**.
5. View the AI-generated response.
6. Provide feedback using the Helpful or Not Helpful buttons.

---

## Example Use Cases

### Question Answering

Input:

```
What is Prompt Engineering?
```

### Text Summarization

Input:

```
Paste a long article or paragraph.
```

### Content Generation

Input:

```
AI startup ideas for students
```

---

## Learning Outcomes

This project demonstrates:

* Prompt Engineering
* OpenAI API Integration
* LangChain Prompt Templates
* Streamlit User Interface Development
* Feedback Collection and Storage
* Python Application Development

---

## Author

**Ishika**

