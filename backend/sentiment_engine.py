try:
    from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
    HAS_TRANS = True
except Exception:
    HAS_TRANS = False
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

class SentimentEngine:
    def __init__(self):
        self.vader = SentimentIntensityAnalyzer()
        self.pipeline = None
        if HAS_TRANS:
            try:
                tokenizer = AutoTokenizer.from_pretrained('ProsusAI/finbert')
                model = AutoModelForSequenceClassification.from_pretrained('ProsusAI/finbert')
                self.pipeline = pipeline('sentiment-analysis', model=model, tokenizer=tokenizer)
            except Exception:
                self.pipeline = None

    def score(self, text: str):
        text = (text or '').strip()
        if not text: return ('Neutral', 0.5)
        if self.pipeline:
            try:
                out = self.pipeline(text[:512])[0]
                lbl = out.get('label','NEUTRAL').lower()
                sc = float(out.get('score',0.5))
                if lbl=='positive':
                    return ('Bullish', sc)
                if lbl=='negative':
                    return ('Bearish', sc)
                return ('Neutral', sc)
            except Exception:
                pass
        vs = self.vader.polarity_scores(text)
        c = vs.get('compound',0.0)
        if c >= 0.2: return ('Bullish', c)
        if c <= -0.2: return ('Bearish', -c)
        return ('Neutral', abs(c))
