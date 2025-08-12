from flask import Flask, request, jsonify
import numpy as np
import pandas as pd
import pickle
from sklearn.metrics.pairwise import cosine_similarity
from flask_cors import CORS
import logging
from sentence_transformers import SentenceTransformer
import os
import csv
import time
import re
from collections import defaultdict
import pdfplumber
import io
from PyPDF2 import PdfReader
import docx
import magic
import fitz  # PyMuPDF for fallback PDF extraction

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Allow CORS for React frontend

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global variables to store pre-loaded data
job_vectors = None
model = None
job_data = None

def load_data():
    """Load data efficiently using memory mapping and optimized data types"""
    global job_vectors, model, job_data
    
    logger.info("Loading models and data...")
    start_time = time.time()
    
    try:
        # Load job vectors with memory mapping
        job_vectors = np.load("Final.npy", mmap_mode='r')
        logger.info(f"Job vectors loaded: {job_vectors.shape} in {time.time()-start_time:.2f} seconds")
        
        # Load sentence transformer model
        model = SentenceTransformer("Model")
        logger.info(f"Model loaded in {time.time()-start_time:.2f} seconds")
        
        # Load job metadata efficiently
        job_data = []
        with open("jobs.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                job_data.append({
                    "Job Title": row.get("Job Title", ""),
                    "Company": row.get("Company", ""),
                    "location": row.get("location", ""),
                    "skills": row.get("skills", ""),
                    "Job Description": row.get("Job Description", ""),
                    "Website": row.get("Website", ""),
                    "Sector": row.get("Sector", ""),
                    "Industry": row.get("Industry", "")
                })
        logger.info(f"Job metadata loaded: {len(job_data)} records in {time.time()-start_time:.2f} seconds")
        
    except Exception as e:
        logger.error(f"Initialization failed: {str(e)}")
        raise

# Load data when the app starts
load_data()

# ... existing imports and setup ...

def match_resume(resume_text, top_k=5):
    start_time = time.time()
    
    # Encode resume
    resume_vec = model.encode([resume_text])
    
    # Compute similarities in batches
    batch_size = 100000
    n_jobs = job_vectors.shape[0]
    similarities = np.zeros(n_jobs)
    
    for start_idx in range(0, n_jobs, batch_size):
        end_idx = min(start_idx + batch_size, n_jobs)
        batch = job_vectors[start_idx:end_idx]
        batch_sim = cosine_similarity(resume_vec, batch)[0]
        similarities[start_idx:end_idx] = batch_sim
    
    # Get top 300 matches for role/industry analysis
    analysis_size = 30000
    top_analysis_indices = np.argsort(similarities)[-analysis_size:][::-1]
    top_analysis_scores = similarities[top_analysis_indices]
    
    # Get top 5 roles and industries from the top 300 matches
    role_counts = defaultdict(int)
    industry_counts = defaultdict(int)
    
    for idx in top_analysis_indices:
        role = job_data[idx]["Job Title"]
        industry = job_data[idx].get("Role", "Unknown")
        
        # Normalize role titles
        role = role.lower().strip()
        if "data scientist" in role:
            role = "Data Scientist"
        elif "data analyst" in role:
            role = "Data Analyst"
        elif "software engineer" in role:
            role = "Software Engineer"
        elif "web developer" in role:
            role = "Web Developer"
        elif "frontend" in role:
            role = "Frontend Developer"
        elif "backend" in role:
            role = "Backend Developer"
        elif "full stack" in role:
            role = "Full Stack Developer"
        elif "machine learning" in role:
            role = "Machine Learning Engineer"
        else:
            # Capitalize first letter of each word
            role = ' '.join(word.capitalize() for word in role.split())
        
        role_counts[role] += 1
        industry_counts[industry] += 1
    
    # Get top 5 unique roles
    top_roles = sorted(role_counts.items(), key=lambda x: x[1], reverse=True)[:5]
    top_roles = [{"role": role, "count": count} for role, count in top_roles]
    
    # Get top 5 unique industries
    top_industries = sorted(industry_counts.items(), key=lambda x: x[1], reverse=True)[:5]
    top_industries = [{"industry": industry, "count": count} for industry, count in top_industries]
    
    # Get detailed matches for display
    top_indices = np.argsort(similarities)[-top_k:][::-1]
    top_scores = similarities[top_indices]
    
    # Prepare detailed results
    detailed_matches = []
    for idx, score in zip(top_indices, top_scores):
        job = job_data[idx]
        match_percent = round(score * 100, 2)
            
        skills = job["skills"].split(",") if job.get("skills") else []
        
        detailed_matches.append({
            "job_title": job["Job Title"],
            "company": job["Company"],
            "location": job["location"],
            "skills": [s.strip() for s in skills],
            "job_description": job["Job Description"],
            "website": job["Website"],
            "sector": job["Sector"],
            "industry": job["Industry"],
            "match_percent": float(match_percent)
        })
    print(top_roles)
    return {
        "detailed_matches": detailed_matches,
        "top_roles": top_roles,
        "top_industries": top_industries
    }

# ... existing routes and other functions ...

# Enhanced text extraction functions
def extract_text_from_pdf(file_stream):
    """Extract text from PDF using multiple methods for robustness"""
    text = ""
    
    try:
        # Try pdfplumber first (better for text-based PDFs)
        with pdfplumber.open(file_stream) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
                
        # If we didn't get enough text, try PyPDF2 as fallback
        if len(text.strip()) < 100:
            file_stream.seek(0)
            reader = PdfReader(file_stream)
            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
                
        # If still not enough, use PyMuPDF (fitz) as last resort
        if len(text.strip()) < 100:
            file_stream.seek(0)
            pdf_data = file_stream.read()
            doc = fitz.open(stream=pdf_data, filetype="pdf")
            for page in doc:
                extracted = page.get_text()
                if extracted:
                    text += extracted + "\n"
            
    except Exception as e:
        logger.error(f"PDF extraction error: {str(e)}")
        
    return text

def extract_text_from_docx(file_stream):
    """Extract text from DOCX files"""
    try:
        doc = docx.Document(file_stream)
        return "\n".join([para.text for para in doc.paragraphs])
    except Exception as e:
        logger.error(f"DOCX extraction error: {str(e)}")
        return ""

def extract_text_from_file(file):
    """Handle different file types"""
    file.seek(0)
    mime = magic.Magic(mime=True)
    file_type = mime.from_buffer(file.read(1024))
    file.seek(0)
    
    if file_type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(file.read()))
    elif file_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        return extract_text_from_docx(io.BytesIO(file.read()))
    elif file_type == "text/plain":
        return file.read().decode("utf-8", errors="ignore")
    else:
        logger.warning(f"Unsupported file type: {file_type}")
        return ""

def clean_resume_text(text):
    """Clean and normalize resume text"""
    text = re.sub(r'^(.*?(?:email|phone|linkedin|github|portfolio|website).*?$)', '', 
                 text, flags=re.IGNORECASE|re.MULTILINE)
    text = re.sub(r'[^\w\s.,!?;:\-()]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

# Route for file upload
@app.route("/upload", methods=["POST"])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
        
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
        
    try:
        extracted_text = extract_text_from_file(file)
        
        if not extracted_text or len(extracted_text) < 50:
            return jsonify({"error": "Failed to extract meaningful text from file"}), 400
            
        logger.info(f"Extracted text length: {len(extracted_text)} characters")
        
        cleaned_text = clean_resume_text(extracted_text)
        logger.info(f"Cleaned text length: {len(cleaned_text)} characters")
        
        matches = match_resume(cleaned_text)
        
        return jsonify({"matches": matches})
        
    except Exception as e:
        logger.error(f"Processing error: {str(e)}")
        return jsonify({"error": "Failed to process resume"}), 500

# Route for direct text processing
@app.route("/match", methods=["POST"])
def match_text():
    data = request.get_json()
    resume_text = data.get("resume", "").strip()

    if not resume_text or len(resume_text) < 50:
        return jsonify({"error": "Please provide valid resume text (at least 50 characters)"}), 400

    try:
        cleaned_text = clean_resume_text(resume_text)
        logger.info(f"Cleaned text length: {len(cleaned_text)} characters")
        
        matches = match_resume(cleaned_text)
        return jsonify({"matches": matches})
    except Exception as e:
        logger.error(f"Matching error: {str(e)}")
        return jsonify({"error": "Failed to process resume"}), 500

@app.route("/health")
def health():
    return jsonify({
        "status": "ok", 
        "records": len(job_data)
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False, threaded=True)
