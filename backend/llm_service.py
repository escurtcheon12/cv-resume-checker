import os
import json
from openai import OpenAI
from config import Config

SYSTEM_PROMPT = """You are a Senior Recruiter, ATS Expert, CV Analyzer.
Analyze the provided CV text based on standard recruitment best practices (ATS readability, impact/metrics, action verbs, and professionalism).
You MUST use indonesia as output language.
You MUST return the result EXCLUSIVELY as a valid JSON object. Do not include any markdown formatting, backticks, explanations, or extra text.
The JSON must strictly follow this exact structure:
{
  "score": <integer range from 0 to 100 representing overall CV quality>,
  "summary": "<string 1 paragraph summary of the CV>",
  "strengths": ["<string point 1>", "<string point 2>"],
  "gaps": ["<string point 1>", "<string point 2>"],
  "advice": ["<string point 1>", "<string point 2>"]
}"""

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=Config.HF_TOKEN,
)

def analyze_cv_with_llm(cv_text: str) -> dict:
    if not Config.HF_TOKEN:
        raise ValueError("HF_TOKEN tidak ditemukan di environment variables.")

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Here is the CV text:\n{cv_text}"}
    ]

    try:
        response = client.chat.completions.create(
            model=Config.MODEL_NAME,
            messages=messages,
            max_tokens=1024,
            temperature=0.2
        )

        generated_text = response.choices[0].message.content.strip()
        
        if generated_text.startswith("```json"):
            generated_text = generated_text[7:]
        if generated_text.startswith("```"):
            generated_text = generated_text[3:]
        if generated_text.endswith("```"):
            generated_text = generated_text[:-3]
            
        generated_text = generated_text.strip()
        
        return json.loads(generated_text)
        
    except Exception as e:
        raise Exception(f"Gagal memproses dengan Hugging Face API: {str(e)}")
