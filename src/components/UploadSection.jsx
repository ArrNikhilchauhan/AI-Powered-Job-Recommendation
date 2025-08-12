import React, { useState } from 'react';
import './UploadSection.css';

const UploadSection = ({ onAnalyze, isLoading, error }) => {
  const [file, setFile] = useState(null);
  
  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    setFile(selectedFile);
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onAnalyze(file);
  };

  return (
    <section className="upload-section">
      <div className="section-header">
        <h2>Find Your Perfect Career Match</h2>
        <p>Upload your resume and let our AI analyze your skills to recommend the best roles and companies for you.</p>
      </div>
      
      <div className="upload-container">
        <div className="upload-info">
          <h3>How It Works</h3>
          <ul className="steps-list">
            <li className="step-item">
              <div className="step-number">1</div>
              <p>Upload your resume in PDF or DOCX format</p>
            </li>
            <li className="step-item">
              <div className="step-number">2</div>
              <p>Our AI analyzes your skills and experience</p>
            </li>
            <li className="step-item">
              <div className="step-number">3</div>
              <p>Get personalized career recommendations</p>
            </li>
          </ul>
          
          <div className="info-box">
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">
              <path d="M10 18a8 8 0 100-16 8 8 0 000 16zm.707-10.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" />
            </svg>
            <p>We use advanced AI to match your profile with thousands of job descriptions and company requirements.</p>
          </div>
        </div>
        
        <form className="upload-form" onSubmit={handleSubmit}>
          <div className="file-upload-area">
            <input 
              type="file" 
              id="resume-upload" 
              className="file-input" 
              accept=".pdf,.docx,.doc" 
              onChange={handleFileChange}
            />
            <div className="upload-label">
              <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">
                <path d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
              </svg>
              <div className="file-info">
                <h4>{file ? file.name : 'Upload your resume'}</h4>
                <p>{file ? 'Click to change file' : 'PDF or DOCX files only (max 5MB)'}</p>
              </div>
              <label htmlFor="resume-upload" className="browse-button">
                Browse Files
              </label>
            </div>
          </div>
          
          {error && (
            <div className="error-message">
              <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">
                <path d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" />
              </svg>
              {error}
            </div>
          )}
          
          <button 
            type="submit" 
            className="submit-button"
            disabled={isLoading || !file}
          >
            {isLoading ? (
              <div className="loading-indicator">
                <div className="spinner"></div>
                Analyzing your resume...
              </div>
            ) : (
              'Analyze My Resume'
            )}
          </button>
        </form>
      </div>
    </section>
  );
};

export default UploadSection;