import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
from parser import extract_text
from llm_service import analyze_cv_with_llm
from config import Config

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc'}

Config.validate()

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/api/analyze-cv', methods=['POST'])
def analyze_cv():
    if 'file' not in request.files:
        return jsonify({"error": "Tidak ada file yang diunggah"}), 400
    
    file = request.files['file']

    if file.filename == '':
        return jsonify({"error": "Nama file kosong"}), 400
        
    if not allowed_file(file.filename):
        return jsonify({"error": "Format file tidak didukung. Harap unggah PDF atau DOCX."}), 400

    try:
        file_bytes = file.read()
        cv_text = extract_text(file_bytes, file.filename)
        
        del file_bytes
        
        if not cv_text or len(cv_text.strip()) < 50:
            return jsonify({"error": "Teks dalam CV tidak dapat diekstrak atau terlalu pendek."}), 400

        analysis_result = analyze_cv_with_llm(cv_text)

        del cv_text

        return jsonify(analysis_result), 200

    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except Exception as e:
        return jsonify({"error": f"Terjadi kesalahan server: {str(e)}"}), 500

@app.errorhandler(413)
def request_entity_too_large(error):
    return jsonify({"error": "Ukuran file terlalu besar. Maksimal 2MB."}), 413

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
