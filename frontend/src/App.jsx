import React, { useState } from 'react';
import './App.css';
import AnalysisForm from './components/AnalysisForm';
import ResultCard from './components/ResultCard';

function App() {
  const [result, setResult] = useState(null);

  return (
    <div className="App">
      <header>
        <h1>
          Media <span className="text-gradient">Authenticity</span><br />
          Detector
        </h1>
        <p className="subtitle">
          AI-Powered forensic detection for Text, URLs, Images, and Videos
        </p>
      </header>

      <main>
        <AnalysisForm onResult={setResult} />
        <ResultCard result={result} />
      </main>
    </div>
  );
}

export default App;
