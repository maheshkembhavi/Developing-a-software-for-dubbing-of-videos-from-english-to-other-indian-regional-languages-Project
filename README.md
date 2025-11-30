# AI Video Dubbing Studio (Python + Flask)

This web application dubs videos from English to various Indian regional languages using the Google Gemini API. The backend is built with Python and Flask, and the frontend uses standard HTML, CSS, and JavaScript.

## Features

-   Upload video files directly from your computer.
-   Load videos directly from a YouTube URL.
-   (Simulated) Automatic fetching of English transcripts from YouTube videos.
-   Translate English transcripts into 10 different Indian languages.
-   Generate high-quality dubbed audio using Gemini's text-to-speech capabilities.
-   Preview the original video with the newly generated audio.
-   Download the dubbed audio as a `.wav` file.

## Project Structure
/
|-- app.py # Main Flask application
|-- requirements.txt # Python dependencies
|-- .env # For storing your API key (create this yourself)
|-- templates/
| |-- index.html # Frontend HTML structure
|-- static/
| |-- script.js # Frontend JavaScript logic
| |-- style.css # Custom CSS styles
|-- README.md # This file
## Setup and Installation

Follow these steps to run the application on your local machine.

### Prerequisites

-   Python 3.8 or newer
-   `pip` (Python package installer)
-   A Google Gemini API Key. You can get one from [Google AI Studio](https://aistudio.google.com/app/apikey).

### Step 1: Clone the Repository

If you're using git, clone the repository. Otherwise, create the directory structure and files as listed above.

```bash
git clone <repository_url>
cd <repository_directory>
Step 2: Create a Python Virtual Environment
It's highly recommended to use a virtual environment to manage project dependencies.
code
Bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
.\venv\Scripts\activate
Step 3: Install Dependencies
Install all the required Python packages from the requirements.txt file.
code
Bash
pip install -r requirements.txt
Step 4: Set Up Your API Key
Create a new file named .env in the root directory of the project.
Open the .env file and add your Google Gemini API key as follows:
code
Code
API_KEY="YOUR_GEMINI_API_KEY_HERE"
Replace "YOUR_GEMINI_API_KEY_HERE" with your actual key.
Step 5: Run the Flask Application
Now you are ready to start the server.
code
Bash
flask run
You should see output indicating that the server is running, typically on http://127.0.0.1:5000.
Step 6: Access the Application
Open your web browser and navigate to the address provided in the terminal, usually:
http://127.0.0.1:5000
You should now see the AI Video Dubbing Studio interface and can start using it.
