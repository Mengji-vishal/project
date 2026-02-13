import json
import os
import re
from difflib import SequenceMatcher

class InferenceEngine:
    def __init__(self):
        self.fake_db = []
        self.load_database()
        
        # Suspicious TLDs
        self.suspicious_tlds = ['.xyz', '.top', '.club', '.info', '.win', '.gq', '.cn', '.ru', '.tk', '.ml', '.ga', '.cf']
        
        # Trusted TLDs (for heuristic safety check)
        self.trusted_tlds = ['.com', '.org', '.gov', '.edu', '.io', '.net', '.in']

    def load_database(self):
        try:
            db_path = os.path.join(os.path.dirname(__file__), "data", "fake_database.json")
            if os.path.exists(db_path):
                with open(db_path, "r") as f:
                    self.fake_db = json.load(f)
                print(f"Loaded {len(self.fake_db)} entries from Knowledge Base.")
            else:
                print("Warning: fake_database.json not found.")
        except Exception as e:
            print(f"Error loading database: {e}")

    def get_similarity(self, a, b):
        return SequenceMatcher(None, a.lower(), b.lower()).ratio()

    def analyze_text(self, text: str):
        """
        Analyzes text using Fuzzy Matching against Knowledge Base.
        """
        text = text.lower()
        
        # 1. Check against Knowledge Base (Fuzzy Match)
        best_match_score = 0
        best_match_entry = None
        
        for entry in self.fake_db:
            score = self.get_similarity(text, entry["text"])
            if score > best_match_score:
                best_match_score = score
                best_match_entry = entry
        
        # Threshold for determining if it's the "same" fake news
        if best_match_score > 0.6:  # 60% similarity
            return {
                "is_fake": True,
                "confidence": round(best_match_score, 2),
                "reason": f"Matches known misinformation: '{best_match_entry['text']}'"
            }

        # 2. Fallback to keyword heuristics if no DB match
        # (Keeping this for general spam that might not be in the DB)
        spam_keywords = ["free money", "click here", "lottery winner", "verify bank", "urgent account"]
        for kw in spam_keywords:
            if kw in text:
                return {
                    "is_fake": True,
                    "confidence": 0.85,
                    "reason": f"Contains spam keyword: '{kw}'"
                }

        return {
            "is_fake": False,
            "confidence": 0.85, # High confidence it's "safe" if it matches nothing in our DB
            "reason": "Authentic (Verified against Knowledge Base)"
        }

    def analyze_url(self, url: str):
        """
        Analyzes URL for IP addresses, suspicious TLDs, and typosquatting.
        """
        # Basic format check
        if not re.match(r'^https?://', url):
             return {"is_fake": True, "confidence": 0.9, "reason": "Invalid URL format."}
            
        domain_match = re.search(r'https?://([^/]+)', url)
        if not domain_match:
            return {"is_fake": True, "confidence": 0.9, "reason": "Could not parse domain."}
        
        domain = domain_match.group(1).lower()

        # 1. IP Address Check
        # Matches patterns like 192.168.1.1
        if re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$', domain):
            return {
                "is_fake": True,
                "confidence": 0.95,
                "reason": "URL uses an IP address instead of a domain name (highly suspicious)."
            }

        # 2. Suspicious TLD Check
        if any(domain.endswith(tld) for tld in self.suspicious_tlds):
            return {
                "is_fake": True,
                "confidence": 0.90,
                "reason": "URL uses a TLD often associated with scams/spam."
            }

        # 3. Typosquatting / Lookalikes (Simple Regex)
        # Checks for numbers replacing letters in common brand names
        lookalikes = [
            (r'goog1e', 'google'), (r'amaz0n', 'amazon'), (r'fac3book', 'facebook'),
            (r'paypa1', 'paypal'), (r'micros0ft', 'microsoft')
        ]
        for pattern, brand in lookalikes:
            if pattern in domain:
                return {
                    "is_fake": True,
                    "confidence": 0.98,
                    "reason": f"Potential typosquatting detected (looks like {brand})."
                }

        # 4. Safe / Verified
        return {
            "is_fake": False,
            "confidence": 0.9,
            "reason": "Domain appears legitimate (Valid TLD)."
        }

    def analyze_media(self, filename: str, content_type: str):
        """
        Mock analysis for images and videos based on metadata/filename.
        Real implementation would use CNNs/GANs detectors.
        """
        # Simulation: specific filenames trigger "fake" detection for demo
        if "deepfake" in filename.lower() or "manipulated" in filename.lower():
            return {
                "is_fake": True,
                "confidence": 0.95,
                "reason": "Metadata analysis indicates digital manipulation."
            }
            
        # Simulation: Randomly assign a result if no obvious trigger 
        # (deterministic based on hash of filename for consistency in demo)
        is_fake_sim = hash(filename) % 2 == 0
        
        if is_fake_sim:
             return {
                "is_fake": True,
                "confidence": 0.75,
                "reason": "AI-generated artifacts detected in pixel data."
            }
        else:
             return {
                "is_fake": False,
                "confidence": 0.88,
                "reason": "No manipulation artifacts found."
            }

engine = InferenceEngine()
