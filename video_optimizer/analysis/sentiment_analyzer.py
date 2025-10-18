"""
Sentiment and Emotional Energy Analysis Module
============================================

Analyzes video content for emotional patterns, sentiment changes,
and energy levels to identify engaging moments and viral potential.
"""

import logging
from typing import Dict, List, Tuple, Any, Optional
import numpy as np
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import nltk
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
import re
from collections import defaultdict

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SentimentAnalyzer:
    """
    Advanced sentiment and emotional energy analyzer that combines multiple
    approaches to detect excitement, tension, humor, and surprise moments.
    """
    
    def __init__(self, use_transformers: bool = True):
        """
        Initialize the sentiment analyzer.
        
        Args:
            use_transformers: Whether to use transformer-based models for advanced analysis
        """
        self.use_transformers = use_transformers
        self.vader_analyzer = SentimentIntensityAnalyzer()
        
        # Initialize transformer models if requested
        self.emotion_classifier = None
        self.sentiment_classifier = None
        
        if use_transformers:
            self._load_transformer_models()
    
    def _load_transformer_models(self):
        """Load pre-trained transformer models for emotion and sentiment analysis."""
        try:
            logger.info("Loading transformer models...")
            
            # Emotion classification model
            self.emotion_classifier = pipeline(
                "text-classification",
                model="j-hartmann/emotion-english-distilroberta-base",
                device=-1  # Use CPU
            )
            
            # Advanced sentiment model
            self.sentiment_classifier = pipeline(
                "sentiment-analysis",
                model="cardiffnlp/twitter-roberta-base-sentiment-latest",
                device=-1  # Use CPU
            )
            
            logger.info("Transformer models loaded successfully")
            
        except Exception as e:
            logger.warning(f"Failed to load transformer models: {e}")
            logger.info("Falling back to traditional methods only")
            self.use_transformers = False
    
    def analyze_transcript(self, transcript_data: Dict[str, Any], 
                          audio_features: Dict[str, Any]) -> Dict[str, Any]:
        """
        Perform comprehensive sentiment and emotional analysis on transcript.
        
        Args:
            transcript_data: Transcript data from VideoProcessor
            audio_features: Audio features from VideoProcessor
            
        Returns:
            Dictionary containing sentiment analysis results
        """
        logger.info("Starting sentiment and emotional analysis...")
        
        segments = transcript_data.get('segments', [])
        full_text = transcript_data.get('full_text', '')
        
        if not segments:
            logger.warning("No transcript segments found")
            return {}
        
        # Analyze each segment
        segment_analysis = []
        for segment in segments:
            analysis = self._analyze_segment(segment, audio_features)
            segment_analysis.append(analysis)
        
        # Overall analysis
        overall_analysis = self._analyze_overall_sentiment(full_text)
        
        # Detect emotional peaks and patterns
        emotional_patterns = self._detect_emotional_patterns(segment_analysis)
        
        # Identify viral moments based on sentiment and energy
        viral_moments = self._identify_viral_moments(segment_analysis, audio_features)
        
        results = {
            'segment_analysis': segment_analysis,
            'overall_sentiment': overall_analysis,
            'emotional_patterns': emotional_patterns,
            'viral_moments': viral_moments,
            'sentiment_summary': self._generate_sentiment_summary(
                overall_analysis, emotional_patterns, viral_moments
            )
        }
        
        logger.info("Sentiment analysis completed")
        return results
    
    def _analyze_segment(self, segment: Dict[str, Any], 
                        audio_features: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze sentiment and emotion for a single transcript segment."""
        text = segment['text']
        start_time = segment['start']
        end_time = segment['end']
        
        # Basic sentiment analysis with VADER
        vader_scores = self.vader_analyzer.polarity_scores(text)
        
        # TextBlob sentiment
        blob = TextBlob(text)
        textblob_sentiment = {
            'polarity': blob.sentiment.polarity,
            'subjectivity': blob.sentiment.subjectivity
        }
        
        # Advanced analysis with transformers
        transformer_results = {}
        if self.use_transformers and self.emotion_classifier:
            try:
                # Emotion classification
                emotions = self.emotion_classifier(text)
                transformer_results['emotions'] = emotions
                
                # Advanced sentiment
                if self.sentiment_classifier:
                    sentiment = self.sentiment_classifier(text)
                    transformer_results['sentiment'] = sentiment
                    
            except Exception as e:
                logger.warning(f"Transformer analysis failed for segment: {e}")
        
        # Audio energy correlation
        audio_energy = self._get_audio_energy_for_timespan(
            audio_features, start_time, end_time
        )
        
        # Content analysis
        content_features = self._analyze_content_features(text)
        
        # Engagement score calculation
        engagement_score = self._calculate_engagement_score(
            vader_scores, textblob_sentiment, transformer_results, 
            audio_energy, content_features
        )
        
        return {
            'start': start_time,
            'end': end_time,
            'text': text,
            'vader_sentiment': vader_scores,
            'textblob_sentiment': textblob_sentiment,
            'transformer_results': transformer_results,
            'audio_energy': audio_energy,
            'content_features': content_features,
            'engagement_score': engagement_score
        }
    
    def _analyze_overall_sentiment(self, full_text: str) -> Dict[str, Any]:
        """Analyze overall sentiment of the entire video."""
        # VADER analysis
        vader_scores = self.vader_analyzer.polarity_scores(full_text)
        
        # TextBlob analysis
        blob = TextBlob(full_text)
        
        # Word frequency analysis
        words = full_text.lower().split()
        word_freq = defaultdict(int)
        for word in words:
            clean_word = re.sub(r'[^\w]', '', word)
            if len(clean_word) > 2:
                word_freq[clean_word] += 1
        
        # Emotional keywords detection
        emotional_keywords = self._detect_emotional_keywords(full_text)
        
        return {
            'vader_compound': vader_scores['compound'],
            'vader_positive': vader_scores['pos'],
            'vader_negative': vader_scores['neg'],
            'vader_neutral': vader_scores['neu'],
            'textblob_polarity': blob.sentiment.polarity,
            'textblob_subjectivity': blob.sentiment.subjectivity,
            'word_count': len(words),
            'unique_words': len(set(words)),
            'emotional_keywords': emotional_keywords,
            'top_words': dict(sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:10])
        }
    
    def _detect_emotional_patterns(self, segment_analysis: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Detect patterns in emotional content across segments."""
        if not segment_analysis:
            return {}
        
        # Extract sentiment scores over time
        sentiment_timeline = []
        engagement_timeline = []
        energy_timeline = []
        
        for segment in segment_analysis:
            sentiment_timeline.append({
                'time': segment['start'],
                'compound': segment['vader_sentiment']['compound'],
                'positive': segment['vader_sentiment']['pos'],
                'negative': segment['vader_sentiment']['neg']
            })
            
            engagement_timeline.append({
                'time': segment['start'],
                'score': segment['engagement_score']
            })
            
            energy_timeline.append({
                'time': segment['start'],
                'energy': segment['audio_energy']['mean_rms']
            })
        
        # Detect peaks and valleys
        engagement_scores = [s['score'] for s in engagement_timeline]
        engagement_peaks = self._find_peaks(engagement_scores, segment_analysis)
        
        sentiment_scores = [s['compound'] for s in sentiment_timeline]
        sentiment_changes = self._detect_sentiment_changes(sentiment_scores, segment_analysis)
        
        # Emotional arc analysis
        emotional_arc = self._analyze_emotional_arc(sentiment_timeline)
        
        return {
            'sentiment_timeline': sentiment_timeline,
            'engagement_timeline': engagement_timeline,
            'energy_timeline': energy_timeline,
            'engagement_peaks': engagement_peaks,
            'sentiment_changes': sentiment_changes,
            'emotional_arc': emotional_arc
        }
    
    def _identify_viral_moments(self, segment_analysis: List[Dict[str, Any]], 
                               audio_features: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Identify moments with high viral potential."""
        viral_moments = []
        
        for segment in segment_analysis:
            viral_score = 0
            reasons = []
            
            # High engagement score
            if segment['engagement_score'] > 0.7:
                viral_score += 0.3
                reasons.append("high_engagement")
            
            # Strong positive or negative sentiment
            compound = segment['vader_sentiment']['compound']
            if abs(compound) > 0.6:
                viral_score += 0.2
                reasons.append("strong_sentiment")
            
            # High audio energy
            if segment['audio_energy']['mean_rms'] > segment['audio_energy'].get('threshold', 0.1):
                viral_score += 0.2
                reasons.append("high_energy")
            
            # Emotional keywords
            if segment['content_features']['has_emotional_words']:
                viral_score += 0.15
                reasons.append("emotional_content")
            
            # Question or exclamation
            if segment['content_features']['has_questions'] or segment['content_features']['has_exclamations']:
                viral_score += 0.1
                reasons.append("engaging_punctuation")
            
            # Humor indicators
            if segment['content_features']['humor_score'] > 0.5:
                viral_score += 0.15
                reasons.append("humor")
            
            # If transformer emotions available
            if 'emotions' in segment['transformer_results']:
                emotions = segment['transformer_results']['emotions']
                if emotions and len(emotions) > 0:
                    top_emotion = emotions[0]
                    if top_emotion['label'] in ['joy', 'surprise', 'excitement'] and top_emotion['score'] > 0.7:
                        viral_score += 0.2
                        reasons.append(f"strong_{top_emotion['label']}")
            
            # Only include if viral score is significant
            if viral_score > 0.4:
                viral_moments.append({
                    'start': segment['start'],
                    'end': segment['end'],
                    'text': segment['text'],
                    'viral_score': viral_score,
                    'reasons': reasons,
                    'engagement_score': segment['engagement_score'],
                    'sentiment_compound': compound
                })
        
        # Sort by viral score
        viral_moments.sort(key=lambda x: x['viral_score'], reverse=True)
        
        return viral_moments[:10]  # Return top 10 viral moments
    
    def _get_audio_energy_for_timespan(self, audio_features: Dict[str, Any], 
                                      start_time: float, end_time: float) -> Dict[str, Any]:
        """Get audio energy statistics for a specific time span."""
        if 'rms_energy' not in audio_features or 'frame_times' not in audio_features:
            return {'mean_rms': 0, 'max_rms': 0, 'energy_variance': 0}
        
        frame_times = np.array(audio_features['frame_times'])
        rms_values = np.array(audio_features['rms_energy']['values'])
        
        # Find frames within the time span
        mask = (frame_times >= start_time) & (frame_times <= end_time)
        segment_rms = rms_values[mask]
        
        if len(segment_rms) == 0:
            return {'mean_rms': 0, 'max_rms': 0, 'energy_variance': 0}
        
        return {
            'mean_rms': float(np.mean(segment_rms)),
            'max_rms': float(np.max(segment_rms)),
            'energy_variance': float(np.var(segment_rms)),
            'threshold': audio_features['rms_energy']['mean'] + audio_features['rms_energy']['std']
        }
    
    def _analyze_content_features(self, text: str) -> Dict[str, Any]:
        """Analyze content features that indicate engagement potential."""
        text_lower = text.lower()
        
        # Emotional words
        emotional_words = [
            'amazing', 'incredible', 'awesome', 'fantastic', 'wow', 'omg', 'unbelievable',
            'shocking', 'crazy', 'insane', 'mind-blowing', 'epic', 'legendary', 'viral',
            'hilarious', 'funny', 'laugh', 'lol', 'haha', 'joke', 'comedy',
            'love', 'hate', 'angry', 'excited', 'thrilled', 'devastated', 'heartbroken'
        ]
        
        has_emotional_words = any(word in text_lower for word in emotional_words)
        
        # Questions and exclamations
        has_questions = '?' in text
        has_exclamations = '!' in text
        
        # Numbers and statistics (often engaging)
        has_numbers = bool(re.search(r'\d+', text))
        
        # Superlatives
        superlatives = ['best', 'worst', 'most', 'least', 'biggest', 'smallest', 'first', 'last']
        has_superlatives = any(word in text_lower for word in superlatives)
        
        # Humor indicators
        humor_words = ['funny', 'hilarious', 'joke', 'laugh', 'comedy', 'humor', 'lol', 'haha']
        humor_score = sum(1 for word in humor_words if word in text_lower) / max(len(text.split()), 1)
        
        # Urgency words
        urgency_words = ['now', 'immediately', 'urgent', 'breaking', 'alert', 'quick', 'fast']
        has_urgency = any(word in text_lower for word in urgency_words)
        
        return {
            'has_emotional_words': has_emotional_words,
            'has_questions': has_questions,
            'has_exclamations': has_exclamations,
            'has_numbers': has_numbers,
            'has_superlatives': has_superlatives,
            'humor_score': humor_score,
            'has_urgency': has_urgency,
            'word_count': len(text.split()),
            'character_count': len(text)
        }
    
    def _calculate_engagement_score(self, vader_scores: Dict[str, float],
                                   textblob_sentiment: Dict[str, float],
                                   transformer_results: Dict[str, Any],
                                   audio_energy: Dict[str, Any],
                                   content_features: Dict[str, Any]) -> float:
        """Calculate overall engagement score for a segment."""
        score = 0.0
        
        # Sentiment intensity (both positive and negative can be engaging)
        sentiment_intensity = abs(vader_scores['compound'])
        score += sentiment_intensity * 0.25
        
        # Subjectivity (more subjective content is often more engaging)
        score += textblob_sentiment['subjectivity'] * 0.15
        
        # Audio energy
        score += min(audio_energy['mean_rms'] * 2, 0.2)  # Cap at 0.2
        
        # Content features
        if content_features['has_emotional_words']:
            score += 0.15
        if content_features['has_questions'] or content_features['has_exclamations']:
            score += 0.1
        if content_features['has_superlatives']:
            score += 0.05
        if content_features['humor_score'] > 0:
            score += content_features['humor_score'] * 0.1
        if content_features['has_urgency']:
            score += 0.05
        
        # Transformer emotions boost
        if 'emotions' in transformer_results and transformer_results['emotions']:
            top_emotion = transformer_results['emotions'][0]
            if top_emotion['label'] in ['joy', 'surprise', 'excitement']:
                score += top_emotion['score'] * 0.1
        
        return min(score, 1.0)  # Cap at 1.0
    
    def _find_peaks(self, values: List[float], segments: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Find peaks in engagement scores."""
        if len(values) < 3:
            return []
        
        peaks = []
        for i in range(1, len(values) - 1):
            if values[i] > values[i-1] and values[i] > values[i+1] and values[i] > 0.6:
                peaks.append({
                    'time': segments[i]['start'],
                    'score': values[i],
                    'text': segments[i]['text']
                })
        
        return sorted(peaks, key=lambda x: x['score'], reverse=True)[:5]
    
    def _detect_sentiment_changes(self, sentiment_scores: List[float], 
                                 segments: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Detect significant sentiment changes."""
        changes = []
        
        for i in range(1, len(sentiment_scores)):
            change = sentiment_scores[i] - sentiment_scores[i-1]
            if abs(change) > 0.4:  # Significant change threshold
                changes.append({
                    'time': segments[i]['start'],
                    'change': change,
                    'from_score': sentiment_scores[i-1],
                    'to_score': sentiment_scores[i],
                    'text': segments[i]['text']
                })
        
        return sorted(changes, key=lambda x: abs(x['change']), reverse=True)[:5]
    
    def _analyze_emotional_arc(self, sentiment_timeline: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze the overall emotional arc of the video."""
        if len(sentiment_timeline) < 3:
            return {}
        
        scores = [s['compound'] for s in sentiment_timeline]
        
        # Divide into thirds to analyze arc
        third = len(scores) // 3
        beginning = np.mean(scores[:third]) if third > 0 else scores[0]
        middle = np.mean(scores[third:2*third]) if third > 0 else np.mean(scores)
        end = np.mean(scores[2*third:]) if third > 0 else scores[-1]
        
        # Determine arc type
        arc_type = "flat"
        if end > beginning + 0.2:
            arc_type = "rising"
        elif end < beginning - 0.2:
            arc_type = "falling"
        elif middle > beginning + 0.2 and middle > end + 0.2:
            arc_type = "peak"
        elif middle < beginning - 0.2 and middle < end - 0.2:
            arc_type = "valley"
        
        return {
            'beginning_sentiment': beginning,
            'middle_sentiment': middle,
            'end_sentiment': end,
            'arc_type': arc_type,
            'overall_trend': end - beginning,
            'volatility': np.std(scores)
        }
    
    def _detect_emotional_keywords(self, text: str) -> Dict[str, int]:
        """Detect and count emotional keywords in text."""
        text_lower = text.lower()
        
        emotion_categories = {
            'excitement': ['amazing', 'incredible', 'awesome', 'fantastic', 'wow', 'epic', 'mind-blowing'],
            'humor': ['funny', 'hilarious', 'laugh', 'joke', 'comedy', 'lol', 'haha'],
            'surprise': ['shocking', 'unbelievable', 'crazy', 'insane', 'wow', 'omg'],
            'positive': ['love', 'great', 'excellent', 'perfect', 'wonderful', 'brilliant'],
            'negative': ['hate', 'terrible', 'awful', 'horrible', 'worst', 'disgusting'],
            'intensity': ['very', 'extremely', 'incredibly', 'absolutely', 'totally', 'completely']
        }
        
        keyword_counts = {}
        for category, keywords in emotion_categories.items():
            count = sum(1 for keyword in keywords if keyword in text_lower)
            keyword_counts[category] = count
        
        return keyword_counts
    
    def _generate_sentiment_summary(self, overall_sentiment: Dict[str, Any],
                                   emotional_patterns: Dict[str, Any],
                                   viral_moments: List[Dict[str, Any]]) -> str:
        """Generate a human-readable sentiment summary."""
        summary_parts = []
        
        # Overall sentiment
        compound = overall_sentiment.get('vader_compound', 0)
        if compound > 0.3:
            summary_parts.append("The video has an overall positive tone")
        elif compound < -0.3:
            summary_parts.append("The video has an overall negative tone")
        else:
            summary_parts.append("The video has a neutral tone")
        
        # Emotional arc
        if 'emotional_arc' in emotional_patterns:
            arc = emotional_patterns['emotional_arc']
            arc_type = arc.get('arc_type', 'flat')
            if arc_type == 'rising':
                summary_parts.append("with sentiment improving throughout")
            elif arc_type == 'falling':
                summary_parts.append("with sentiment declining over time")
            elif arc_type == 'peak':
                summary_parts.append("with emotional peaks in the middle")
        
        # Viral potential
        if viral_moments:
            high_viral = [m for m in viral_moments if m['viral_score'] > 0.7]
            if high_viral:
                summary_parts.append(f"The video contains {len(high_viral)} high-potential viral moments")
            else:
                summary_parts.append(f"The video contains {len(viral_moments)} potentially engaging moments")
        
        # Engagement level
        if 'engagement_timeline' in emotional_patterns:
            avg_engagement = np.mean([e['score'] for e in emotional_patterns['engagement_timeline']])
            if avg_engagement > 0.6:
                summary_parts.append("with high overall engagement potential")
            elif avg_engagement > 0.4:
                summary_parts.append("with moderate engagement potential")
        
        return ". ".join(summary_parts) + "."