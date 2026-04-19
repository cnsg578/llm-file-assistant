# LLM File Assistant using Gemini

## Overview
This project is an AI-powered file assistant that uses Google's Gemini API to perform file operations such as reading, searching, listing, and writing files.

## Features
- Read PDF, DOCX, TXT files
- Search keywords in resumes
- List files with metadata
- Write summaries to files
- LLM-based tool calling

## Tech Stack
- Python
- Gemini API
- PyPDF2, python-docx

## Setup

1. Clone repo
2. Install dependencies:
   pip install -r requirements.txt
3. Add .env file:
   GEMINI_API_KEY=your_key

## Run

python llm_file_assistant.py

## Example Queries
- List all files in data/resumes
- Read resume_john_doe.txt
- Find Python in resume_rahul.pdf
- Create summary of resume_john_doe.txt

## Architecture
User → Gemini LLM → Tool Selection → Python Functions → Response

## Sample Query and Output
![alt text](image.png)

![alt text](image-1.png)

![alt text](image-2.png)