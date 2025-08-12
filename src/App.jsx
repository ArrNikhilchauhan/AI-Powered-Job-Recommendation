import React, { useState } from 'react';
import Header from './components/Header';
import UploadSection from './components/UploadSection';
import Features from './components/Features';
import Results from './components/Results';
import './App.css';

function App() {
  const [results, setResults] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  const handleAnalyze = async (file) => {
    if (!file) {
      setError('Please select a file to upload');
      return;
    }
    
    setIsLoading(true);
    setError('');
    
    try {
      const formData = new FormData();
      formData.append('file', file);
      
      const response = await fetch('http://localhost:5000/upload', {
        method: 'POST',
        body: formData,
      });
      
      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Analysis failed');
      }
      
      const data = await response.json();
      setResults(data.matches);
      setIsLoading(false);
    } catch (err) {
      setError(err.message || 'Failed to analyze resume. Please try again.');
      setIsLoading(false);
      console.error(err);
    }
  };

  const handleReset = () => {
    setResults(null);
    setError('');
  };

  return (
    <div className="app-container">
      <Header />
      
      <main>
        {!results ? (
          <>
            <UploadSection 
              onAnalyze={handleAnalyze} 
              isLoading={isLoading} 
              error={error}
            />
            <Features />
          </>
        ) : (
          <Results results={results} onReset={handleReset} />
        )}
      </main>
      
      <footer className="app-footer">
        <p>© 2023 CareerPath AI. All rights reserved.</p>
        <p>Designed for students by career experts</p>
      </footer>
    </div>
  );
}

export default App;