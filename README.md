# AI Card Assistant

## Project Description

This application demonstrates how LLMs can automate writing by generating personalized greeting card messages based on user inputs such as recipient, occasion and tone. Using Google’s Gemini model, the application produces unique, context-aware messages tailored to different scenario and different people.
Note: This project uses Streamlit Secrets (.streamlit/secrets.toml) to securely store the Gemini API key. The secrets file is excluded from version control and must be created locally before running the application.

•	This application allows for the generation of creative and personalised messages instead of relying on repetitive greetings commonly found online.

•	Saves time by producing a customised greetings card message within seconds.

•	Helps users who struggle expressing their thoughts or emotions on paper.

## Features

Recipient Personalisation – Tailor messages for different recipients

Occasion Selection – Can customise the message for different occasions such as birthday, anniversaries, holidays, and more.

Tone Selection – Choose the tone of the greeting card between humour, heartfelt, and more.

Fast Generation – Generates greeting card content within seconds.

## Technical Highlights

•	Developed using Python and Streamlit.

•	Integrated Google Gemini API for AI-powered text generation.

•	Applied prompt engineering techniques to generate creative customised messages.

•	Managed API keys securely using Streamlit Secrets.

•	Designed a clean, interactive web interface for an improved user experience.

## Installation

(requirement.txt contains all the libraries)
1.	Clone the repository
   
    git clone https://github.com/anniesanap/AI-Greeting-Card-Assistant.git

    cd AI-Greeting-Card-Assistant

2.	Install the required dependencies.

    pip install -r requirements.txt

3.	Configure Streamlit Secrets

    Create a `.streamlit/secrets.toml` file and add your Gemini API key

    GOOGLE_API_KEY = "your_api_key"

(Note: To run simple use ‘streamlit run app.py’)

## Screenshot of UI

 <img width="1845" height="798" alt="Screenshot 2026-07-13 141447" src="https://github.com/user-attachments/assets/b9ab7ddf-bbe7-433c-a859-c6462cea4353" />


## Future Improvements

•	Improve the user interface by adding a more visually appealing design with Streamlit. 

•	Allow users to choose from a selection of greeting card templates or create their own custom card with simple drawing tools. 

•	Add email integration so users can send their greeting cards as digital cards directly from the application.



