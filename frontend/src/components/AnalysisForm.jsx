import React, { useState } from 'react';
import axios from 'axios';
import { FileText, Link, Image, Video, ShieldCheck } from 'lucide-react';

const AnalysisForm = ({ onResult }) => {
    const [activeTab, setActiveTab] = useState('text');
    const [loading, setLoading] = useState(false);

    // Form states
    const [textInput, setTextInput] = useState('');
    const [urlInput, setUrlInput] = useState('');
    const [fileInput, setFileInput] = useState(null);

    const API_URL = 'http://localhost:8000';

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        onResult(null);

        try {
            let response;
            if (activeTab === 'text') {
                response = await axios.post(`${API_URL}/predict/text`, { text: textInput });
            } else if (activeTab === 'url') {
                response = await axios.post(`${API_URL}/predict/url`, { url: urlInput });
            } else if (activeTab === 'image') {
                const formData = new FormData();
                formData.append('file', fileInput);
                response = await axios.post(`${API_URL}/predict/image`, formData, {
                    headers: { 'Content-Type': 'multipart/form-data' }
                });
            } else if (activeTab === 'video') {
                const formData = new FormData();
                formData.append('file', fileInput);
                response = await axios.post(`${API_URL}/predict/video`, formData, {
                    headers: { 'Content-Type': 'multipart/form-data' }
                });
            }
            onResult(response.data);
        } catch (error) {
            console.error("Analysis failed:", error);
            alert("Analysis failed. Ensure backend is running.");
        } finally {
            setLoading(false);
        }
    };

    const tabs = [
        { id: 'text', icon: FileText, label: 'Text' },
        { id: 'url', icon: Link, label: 'URL' },
        { id: 'image', icon: Image, label: 'Image' },
        { id: 'video', icon: Video, label: 'Video' },
    ];

    return (
        <div className="analysis-container">
            {/* Tabs */}
            <div className="tabs" style={{ display: 'flex', justifyContent: 'center', gap: '1rem', marginBottom: '2rem' }}>
                {tabs.map(tab => {
                    const Icon = tab.icon;
                    return (
                        <button
                            key={tab.id}
                            className={`btn-tab ${activeTab === tab.id ? 'active' : ''}`}
                            onClick={() => setActiveTab(tab.id)}
                        >
                            <Icon size={18} />
                            {tab.label}
                        </button>
                    );
                })}
            </div>

            <form onSubmit={handleSubmit} className="card">
                {activeTab === 'text' && (
                    <div className="input-group">
                        <span className="input-label">ENTER TEXT TO ANALYZE</span>
                        <textarea
                            rows="6"
                            value={textInput}
                            onChange={(e) => setTextInput(e.target.value)}
                            placeholder="Paste news headline or article snippet here for analysis..."
                            required
                        />
                    </div>
                )}

                {activeTab === 'url' && (
                    <div className="input-group">
                        <span className="input-label">ENTER URL TO VERIFY</span>
                        <input
                            type="text"
                            value={urlInput}
                            onChange={(e) => setUrlInput(e.target.value)}
                            placeholder="https://example.com"
                            required
                        />
                    </div>
                )}

                {(activeTab === 'image' || activeTab === 'video') && (
                    <div className="input-group">
                        <span className="input-label">UPLOAD {activeTab.toUpperCase()} FILE</span>
                        <input
                            type="file"
                            style={{ paddingTop: '10px' }}
                            accept={activeTab === 'image' ? "image/*" : "video/*"}
                            onChange={(e) => setFileInput(e.target.files[0])}
                            required
                        />
                    </div>
                )}

                <div style={{ marginTop: '2rem', display: 'flex', justifyContent: 'center' }}>
                    <button type="submit" className="btn-primary" disabled={loading} style={{ width: 'auto', minWidth: '200px' }}>
                        {loading ? (
                            <span>Analyzing...</span>
                        ) : (
                            <>
                                <ShieldCheck size={20} />
                                ANALYZE CONTENT
                            </>
                        )}
                    </button>
                </div>
            </form>
        </div>
    );
};

export default AnalysisForm;
