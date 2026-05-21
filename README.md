# 🚀 CV / Resume Checker

A minimalist, disposable, and stateless web application designed to provide instant, AI-powered feedback on your CV or Resume.

<img src="assets/ui/upload.png" width="400">
<img src="assets/ui/processing.png" width="400">
<img src="assets/ui/cv_result.png" width="400">

## 🎯 Purpose

The main goal of this project is to help job seekers quickly evaluate their CVs against standard ATS (Applicant Tracking System) and recruitment best practices.

**Key Features:**

- **Disposable & Stateless**: We value your privacy. No databases are used, and uploaded files are processed directly in memory. **Zero data is stored permanently.**
- **AI-Powered Analysis**: Utilizes Hugging Face's act as a Senior Recruiter and ATS Expert.
- **Actionable Feedback**: Provides a comprehensive score, summary, identified strengths, critical gaps, and actionable advice to improve your CV.
- **Fast & Lightweight**: Built with modern, fast technologies to ensure a seamless user experience.

## ✨ UI Highlights

- **Clean & Minimalist Design**: A distraction-free, single-column layout centered on user experience.
- **Drag & Drop Interface**: Intuitive file upload area supporting both `.pdf` and `.docx` formats (Max 2MB).
- **Responsive**: Fully responsive design that looks great on mobile phones, tablets, and desktop computers.
- **Interactive Loading States**: Engaging loading indicators with dynamic text to keep users informed during the AI analysis process.
- **Clear Result Dashboard**: Visual score indicators (color-coded based on performance) and well-structured lists for feedback.

---

## 🛠️ Technology Stack

- **Frontend**: Nuxt.js 4 (Vue 3), Tailwind CSS
- **Backend**: Python, Flask, pdfplumber, python-docx
- **AI Integration**: Hugging Face Inference API (`meta-llama/Llama-3.1-8B`) via `openai` Python client.

---

## 🚀 Getting Started

Follow these instructions to set up the project on your local machine.

### 1. Prerequisites

Ensure you have the following installed:

- [Node.js](https://nodejs.org/) (v18 or newer recommended)
- [Python](https://www.python.org/) (v3.10 or newer recommended)
- A [Hugging Face](https://huggingface.co/) API Token.

### 2. Backend Installation (Python Flask)

The backend is responsible for extracting text from the uploaded files and communicating with the AI model.

1.  Navigate to the backend directory:

    ```bash
    cd backend
    ```

2.  Create a virtual environment:

    ```bash
    python -m venv .venv
    ```

3.  Activate the virtual environment:
    - On Linux/macOS:
      ```bash
      source .venv/bin/activate
      ```
    - On Windows:
      ```bash
      .venv\Scripts\activate
      ```

4.  Install the required dependencies:

    ```bash
    pip install -r requirements.txt
    ```

5.  Set up Environment Variables:
    - Create a `.env` file in the `backend/` directory (you can copy `.env.example` if available).
    - Add your Hugging Face API key:
      ```env
      HF_API_KEY=your_hugging_face_api_token_here
      ```

6.  Start the Flask server:
    ```bash
    python app.py
    ```
    _The backend server will typically run on `http://localhost:5000`._

### 3. Frontend Installation (Nuxt.js)

The frontend provides the user interface for uploading files and displaying the AI's feedback.

1.  Open a new terminal window and navigate to the frontend directory:

    ```bash
    cd frontend
    ```

2.  Install the dependencies using npm (or yarn/pnpm/bun):

    ```bash
    npm install
    ```

3.  Start the development server:
    ```bash
    npm run dev
    ```
    _The frontend server will typically run on `http://localhost:3000` (or `3001` if 3000 is occupied)._

### 4. Usage

1.  Ensure both the Backend and Frontend servers are running.
2.  Open your browser and navigate to the Frontend URL (e.g., `http://localhost:3000`).
3.  Drag and drop your CV/Resume (PDF or DOCX format) into the upload area.
4.  Wait a few seconds for the AI to analyze the document.
5.  Review your score, strengths, gaps, and actionable advice!

---

## 🔒 Security Note

This application is designed to be completely stateless. Files are read directly into memory (`io.BytesIO`) for text extraction and are **never** saved to the local disk. Once the HTTP request is completed, the memory is cleared.
