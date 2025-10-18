"""
Content Optimization Module
==========================

Generates optimized titles, descriptions, tags, and thumbnail concepts
based on video analysis and current platform trends.
"""

import logging
from typing import Dict, List, Tuple, Any, Optional
import re
import random
from collections import Counter, defaultdict
import json

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ContentOptimizer:
    """
    Optimizes video content for maximum engagement and discoverability.
    Generates titles, descriptions, tags, and thumbnail concepts based on
    video analysis and platform best practices.
    """
    
    def __init__(self):
        """Initialize the content optimizer with trending keywords and templates."""
        self.trending_keywords = self._load_trending_keywords()
        self.title_templates = self._load_title_templates()
        self.thumbnail_concepts = self._load_thumbnail_concepts()
    
    def optimize_content(self, video_analysis: Dict[str, Any],
                        sentiment_analysis: Dict[str, Any],
                        highlights: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate optimized content for the video.
        
        Args:
            video_analysis: Results from VideoProcessor
            sentiment_analysis: Results from SentimentAnalyzer
            highlights: Results from HighlightsExtractor
            
        Returns:
            Dictionary containing optimized content
        """
        logger.info("Starting content optimization...")
        
        # Extract key information
        transcript = video_analysis.get('transcript', {})
        metadata = video_analysis.get('metadata', {})
        viral_moments = sentiment_analysis.get('viral_moments', [])
        
        # Generate titles
        titles = self._generate_titles(transcript, sentiment_analysis, highlights)
        
        # Generate description
        description = self._generate_description(transcript, sentiment_analysis, highlights)
        
        # Generate tags
        tags = self._generate_tags(transcript, sentiment_analysis, highlights)
        
        # Generate thumbnail concepts
        thumbnails = self._generate_thumbnail_concepts(transcript, sentiment_analysis, highlights)
        
        # Prepare A/B test recommendations
        ab_test = self._prepare_ab_test(titles, thumbnails)
        
        optimization_results = {
            'titles': titles,
            'description': description,
            'tags': tags,
            'thumbnails': thumbnails,
            'ab_test': ab_test,
            'optimization_metadata': {
                'video_duration': metadata.get('duration', 0),
                'primary_sentiment': sentiment_analysis.get('overall_sentiment', {}).get('vader_compound', 0),
                'viral_moments_count': len(viral_moments),
                'highlights_count': len(highlights)
            }
        }
        
        logger.info("Content optimization completed")
        return optimization_results
    
    def _generate_titles(self, transcript: Dict[str, Any],
                        sentiment_analysis: Dict[str, Any],
                        highlights: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Generate multiple optimized title options."""
        titles = []
        
        # Extract key information
        full_text = transcript.get('full_text', '')
        viral_moments = sentiment_analysis.get('viral_moments', [])
        overall_sentiment = sentiment_analysis.get('overall_sentiment', {})
        
        # Extract key phrases and topics
        key_phrases = self._extract_key_phrases(full_text)
        topics = self._identify_topics(full_text)
        
        # Generate different types of titles
        
        # 1. Question-based titles (high CTR)
        question_titles = self._generate_question_titles(key_phrases, viral_moments)
        titles.extend(question_titles)
        
        # 2. Emotional/Clickbait titles
        emotional_titles = self._generate_emotional_titles(key_phrases, sentiment_analysis)
        titles.extend(emotional_titles)
        
        # 3. Number/List titles
        number_titles = self._generate_number_titles(topics, highlights)
        titles.extend(number_titles)
        
        # 4. Trending format titles
        trending_titles = self._generate_trending_titles(key_phrases, topics)
        titles.extend(trending_titles)
        
        # 5. Viral moment titles
        if viral_moments:
            viral_titles = self._generate_viral_moment_titles(viral_moments)
            titles.extend(viral_titles)
        
        # Score and rank titles
        scored_titles = []
        for title in titles:
            score = self._calculate_title_score(title, sentiment_analysis)
            scored_titles.append({
                'text': title,
                'click_probability': score
            })
        
        # Sort by score and return top 10
        scored_titles.sort(key=lambda x: x['click_probability'], reverse=True)
        return scored_titles[:10]
    
    def _generate_description(self, transcript: Dict[str, Any],
                            sentiment_analysis: Dict[str, Any],
                            highlights: List[Dict[str, Any]]) -> str:
        """Generate an engaging YouTube description."""
        full_text = transcript.get('full_text', '')
        viral_moments = sentiment_analysis.get('viral_moments', [])
        
        # Extract main topics and key points
        key_points = self._extract_key_points(full_text, viral_moments)
        
        # Build description in parts
        description_parts = []
        
        # Hook paragraph
        hook = self._generate_description_hook(key_points, sentiment_analysis)
        description_parts.append(hook)
        
        # Main content summary
        summary = self._generate_content_summary(key_points, highlights)
        description_parts.append(summary)
        
        # Timestamps (if highlights available)
        if highlights:
            timestamps = self._generate_timestamps_section(highlights)
            description_parts.append(timestamps)
        
        # Call to action
        cta = self._generate_call_to_action()
        description_parts.append(cta)
        
        return '\n\n'.join(description_parts)
    
    def _generate_tags(self, transcript: Dict[str, Any],
                      sentiment_analysis: Dict[str, Any],
                      highlights: List[Dict[str, Any]]) -> List[str]:
        """Generate relevant tags for the video."""
        full_text = transcript.get('full_text', '')
        
        tags = set()
        
        # Extract topics and keywords
        topics = self._identify_topics(full_text)
        keywords = self._extract_keywords(full_text)
        
        # Add topic-based tags
        for topic in topics[:5]:
            tags.add(topic.lower())
        
        # Add keyword-based tags
        for keyword in keywords[:10]:
            if len(keyword) > 2:
                tags.add(keyword.lower())
        
        # Add sentiment-based tags
        sentiment_tags = self._get_sentiment_tags(sentiment_analysis)
        tags.update(sentiment_tags)
        
        # Add trending tags
        trending_tags = self._get_trending_tags(topics)
        tags.update(trending_tags)
        
        # Add platform-specific tags
        platform_tags = ['viral', 'trending', 'mustwatch', 'amazing']
        if sentiment_analysis.get('viral_moments'):
            tags.update(platform_tags[:2])
        
        # Filter and clean tags
        clean_tags = []
        for tag in tags:
            clean_tag = re.sub(r'[^\w\s]', '', tag).strip()
            if 2 <= len(clean_tag) <= 20 and clean_tag not in clean_tags:
                clean_tags.append(clean_tag)
        
        return clean_tags[:15]  # YouTube allows up to 15 tags
    
    def _generate_thumbnail_concepts(self, transcript: Dict[str, Any],
                                   sentiment_analysis: Dict[str, Any],
                                   highlights: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Generate thumbnail concept ideas."""
        thumbnails = []
        
        viral_moments = sentiment_analysis.get('viral_moments', [])
        overall_sentiment = sentiment_analysis.get('overall_sentiment', {})
        
        # Concept 1: Emotional reaction thumbnail
        emotion_concept = self._generate_emotion_thumbnail(overall_sentiment, viral_moments)
        thumbnails.append(emotion_concept)
        
        # Concept 2: Text-heavy thumbnail
        text_concept = self._generate_text_thumbnail(highlights, viral_moments)
        thumbnails.append(text_concept)
        
        # Concept 3: Before/after or comparison
        comparison_concept = self._generate_comparison_thumbnail(transcript, highlights)
        thumbnails.append(comparison_concept)
        
        # Concept 4: Question/mystery thumbnail
        mystery_concept = self._generate_mystery_thumbnail(viral_moments, transcript)
        thumbnails.append(mystery_concept)
        
        return thumbnails
    
    def _prepare_ab_test(self, titles: List[Dict[str, str]], 
                        thumbnails: List[Dict[str, str]]) -> Dict[str, Any]:
        """Prepare A/B test recommendations."""
        if len(titles) < 2 or len(thumbnails) < 2:
            return {}
        
        # Select contrasting titles
        title_a = titles[0]['text']  # Highest scoring
        title_b = self._find_contrasting_title(titles[0], titles[1:])
        
        # Select contrasting thumbnails
        thumbnail_a = thumbnails[0]['concept']
        thumbnail_b = thumbnails[1]['concept'] if len(thumbnails) > 1 else thumbnails[0]['concept']
        
        # Predict CTR improvement
        expected_ctr_gain = self._predict_ctr_improvement(titles[0], thumbnails[0])
        
        return {
            'title_a': title_a,
            'title_b': title_b,
            'thumbnail_a': thumbnail_a,
            'thumbnail_b': thumbnail_b,
            'expected_ctr_gain': f"{expected_ctr_gain:.1f}%",
            'test_duration_days': 7,
            'recommended_split': '50/50'
        }
    
    # Helper methods for title generation
    
    def _generate_question_titles(self, key_phrases: List[str], 
                                 viral_moments: List[Dict[str, Any]]) -> List[str]:
        """Generate question-based titles."""
        titles = []
        
        question_templates = [
            "Why {phrase}?",
            "What happens when {phrase}?",
            "How does {phrase} work?",
            "Is {phrase} real?",
            "Can you believe {phrase}?",
            "Did you know {phrase}?",
            "What if {phrase}?",
            "Have you seen {phrase}?"
        ]
        
        for phrase in key_phrases[:3]:
            for template in question_templates[:2]:  # Limit to avoid too many
                title = template.format(phrase=phrase)
                if len(title) <= 60:
                    titles.append(title)
        
        return titles
    
    def _generate_emotional_titles(self, key_phrases: List[str],
                                  sentiment_analysis: Dict[str, Any]) -> List[str]:
        """Generate emotional/clickbait titles."""
        titles = []
        
        emotional_templates = [
            "This {phrase} will blow your mind!",
            "You won't believe this {phrase}",
            "SHOCKING: {phrase}",
            "The truth about {phrase}",
            "This {phrase} changed everything",
            "INCREDIBLE {phrase} revealed",
            "The {phrase} that broke the internet",
            "AMAZING {phrase} you need to see"
        ]
        
        # Choose templates based on sentiment
        compound = sentiment_analysis.get('overall_sentiment', {}).get('vader_compound', 0)
        
        if compound > 0.3:  # Positive content
            selected_templates = [t for t in emotional_templates if any(word in t.lower() 
                                for word in ['amazing', 'incredible', 'blow your mind'])]
        elif compound < -0.3:  # Negative content
            selected_templates = [t for t in emotional_templates if any(word in t.lower() 
                                for word in ['shocking', 'truth', 'won\'t believe'])]
        else:
            selected_templates = emotional_templates[:4]
        
        for phrase in key_phrases[:2]:
            for template in selected_templates[:2]:
                title = template.format(phrase=phrase)
                if len(title) <= 60:
                    titles.append(title)
        
        return titles
    
    def _generate_number_titles(self, topics: List[str], 
                               highlights: List[Dict[str, Any]]) -> List[str]:
        """Generate number/list-based titles."""
        titles = []
        
        number_templates = [
            "{num} {topic} that will surprise you",
            "Top {num} {topic} revealed",
            "{num} secrets about {topic}",
            "{num} things you didn't know about {topic}",
            "{num} {topic} facts that will amaze you"
        ]
        
        numbers = [3, 5, 7, 10]
        
        for topic in topics[:2]:
            for num in numbers[:2]:
                for template in number_templates[:2]:
                    title = template.format(num=num, topic=topic)
                    if len(title) <= 60:
                        titles.append(title)
        
        return titles
    
    def _generate_trending_titles(self, key_phrases: List[str], 
                                 topics: List[str]) -> List[str]:
        """Generate titles using trending formats."""
        titles = []
        
        trending_templates = [
            "POV: {phrase}",
            "{phrase} hits different",
            "Nobody talks about {phrase}",
            "{phrase} is actually insane",
            "The {phrase} everyone's talking about",
            "When {phrase} goes wrong",
            "{phrase} but make it viral"
        ]
        
        for phrase in (key_phrases + topics)[:3]:
            for template in trending_templates[:2]:
                title = template.format(phrase=phrase)
                if len(title) <= 60:
                    titles.append(title)
        
        return titles
    
    def _generate_viral_moment_titles(self, viral_moments: List[Dict[str, Any]]) -> List[str]:
        """Generate titles based on viral moments."""
        titles = []
        
        if not viral_moments:
            return titles
        
        top_moment = viral_moments[0]
        moment_text = top_moment.get('text', '')
        
        # Extract key phrase from viral moment
        words = moment_text.split()[:5]  # First 5 words
        key_phrase = ' '.join(words)
        
        viral_templates = [
            "The moment when {phrase}",
            "You have to see this: {phrase}",
            "This {phrase} broke the internet",
            "VIRAL: {phrase}",
            "Everyone's talking about {phrase}"
        ]
        
        for template in viral_templates:
            title = template.format(phrase=key_phrase)
            if len(title) <= 60:
                titles.append(title)
        
        return titles
    
    def _calculate_title_score(self, title: str, sentiment_analysis: Dict[str, Any]) -> float:
        """Calculate click probability score for a title."""
        score = 0.5  # Base score
        
        title_lower = title.lower()
        
        # Length optimization (40-60 characters is optimal)
        if 40 <= len(title) <= 60:
            score += 0.1
        elif len(title) > 70:
            score -= 0.1
        
        # Emotional words boost
        emotional_words = ['amazing', 'incredible', 'shocking', 'unbelievable', 'insane', 'viral']
        for word in emotional_words:
            if word in title_lower:
                score += 0.05
        
        # Numbers boost
        if re.search(r'\d+', title):
            score += 0.05
        
        # Question mark boost
        if '?' in title:
            score += 0.08
        
        # Exclamation mark boost
        if '!' in title:
            score += 0.03
        
        # Capital words (but not all caps)
        caps_words = [word for word in title.split() if word.isupper() and len(word) > 2]
        if 1 <= len(caps_words) <= 2:
            score += 0.05
        elif len(caps_words) > 3:
            score -= 0.05  # Too much caps is bad
        
        # Trending keywords
        trending_words = ['pov', 'nobody talks about', 'hits different', 'goes wrong']
        for phrase in trending_words:
            if phrase in title_lower:
                score += 0.06
        
        # Sentiment alignment
        viral_moments = sentiment_analysis.get('viral_moments', [])
        if viral_moments and len(viral_moments) > 2:
            score += 0.05  # Boost for videos with viral potential
        
        return min(score, 1.0)
    
    # Helper methods for other content generation
    
    def _extract_key_phrases(self, text: str) -> List[str]:
        """Extract key phrases from text."""
        # Simple extraction based on frequency and importance
        words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
        word_freq = Counter(words)
        
        # Remove common stop words
        stop_words = {'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'her', 'was', 'one', 'our', 'had', 'but', 'words', 'use', 'each', 'which', 'she', 'how', 'its', 'said', 'who', 'oil', 'sit', 'now', 'find', 'long', 'down', 'day', 'did', 'get', 'has', 'him', 'his', 'how', 'man', 'new', 'old', 'see', 'two', 'way', 'boy', 'its', 'let', 'put', 'say', 'she', 'too', 'use'}
        
        filtered_words = {word: freq for word, freq in word_freq.items() 
                         if word not in stop_words and freq > 1}
        
        # Return top words as phrases
        top_words = sorted(filtered_words.items(), key=lambda x: x[1], reverse=True)
        return [word for word, _ in top_words[:10]]
    
    def _identify_topics(self, text: str) -> List[str]:
        """Identify main topics in the text."""
        # Simple topic identification based on noun phrases and frequency
        topics = []
        
        # Look for capitalized words (potential topics/names)
        capitalized = re.findall(r'\b[A-Z][a-z]+\b', text)
        topic_freq = Counter(capitalized)
        
        # Add frequent capitalized words as topics
        for topic, freq in topic_freq.items():
            if freq > 1 and len(topic) > 2:
                topics.append(topic)
        
        # Add some generic topics based on content
        content_lower = text.lower()
        generic_topics = {
            'technology': ['tech', 'computer', 'software', 'app', 'digital'],
            'business': ['money', 'business', 'company', 'market', 'profit'],
            'lifestyle': ['life', 'daily', 'routine', 'habits', 'personal'],
            'entertainment': ['funny', 'comedy', 'show', 'movie', 'entertainment'],
            'education': ['learn', 'study', 'education', 'school', 'knowledge'],
            'health': ['health', 'fitness', 'exercise', 'diet', 'wellness']
        }
        
        for topic, keywords in generic_topics.items():
            if any(keyword in content_lower for keyword in keywords):
                topics.append(topic)
        
        return topics[:5]
    
    def _extract_keywords(self, text: str) -> List[str]:
        """Extract important keywords from text."""
        words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())
        word_freq = Counter(words)
        
        # Filter out very common words
        common_words = {'this', 'that', 'with', 'have', 'will', 'from', 'they', 'know', 'want', 'been', 'good', 'much', 'some', 'time', 'very', 'when', 'come', 'here', 'just', 'like', 'long', 'make', 'many', 'over', 'such', 'take', 'than', 'them', 'well', 'were'}
        
        filtered_words = {word: freq for word, freq in word_freq.items() 
                         if word not in common_words and freq >= 2}
        
        top_keywords = sorted(filtered_words.items(), key=lambda x: x[1], reverse=True)
        return [word for word, _ in top_keywords[:15]]
    
    def _get_sentiment_tags(self, sentiment_analysis: Dict[str, Any]) -> List[str]:
        """Get tags based on sentiment analysis."""
        tags = []
        
        overall_sentiment = sentiment_analysis.get('overall_sentiment', {})
        compound = overall_sentiment.get('vader_compound', 0)
        
        if compound > 0.5:
            tags.extend(['positive', 'uplifting', 'inspiring'])
        elif compound < -0.5:
            tags.extend(['dramatic', 'intense', 'emotional'])
        
        # Check for specific emotions from viral moments
        viral_moments = sentiment_analysis.get('viral_moments', [])
        for moment in viral_moments[:3]:
            reasons = moment.get('reasons', [])
            if 'humor' in reasons:
                tags.append('funny')
            if 'strong_sentiment' in reasons:
                tags.append('emotional')
            if 'high_energy' in reasons:
                tags.append('energetic')
        
        return tags
    
    def _get_trending_tags(self, topics: List[str]) -> List[str]:
        """Get trending tags based on topics."""
        # This would ideally connect to real trending data
        # For now, return some generally trending tags
        trending = ['viral', 'trending', 'fyp', 'foryou', 'mustwatch']
        
        # Add topic-specific trending tags
        topic_trends = {
            'technology': ['tech', 'innovation', 'future'],
            'business': ['entrepreneur', 'success', 'mindset'],
            'lifestyle': ['motivation', 'selfimprovement', 'goals'],
            'entertainment': ['comedy', 'funny', 'entertainment']
        }
        
        for topic in topics:
            if topic.lower() in topic_trends:
                trending.extend(topic_trends[topic.lower()])
        
        return trending[:5]
    
    def _generate_description_hook(self, key_points: List[str], 
                                  sentiment_analysis: Dict[str, Any]) -> str:
        """Generate an engaging opening hook for the description."""
        viral_moments = sentiment_analysis.get('viral_moments', [])
        
        if viral_moments:
            # Use the top viral moment as hook
            top_moment = viral_moments[0]
            return f"🔥 {top_moment['text'][:100]}... This video will blow your mind!"
        
        elif key_points:
            # Use first key point
            return f"✨ {key_points[0]} - and that's just the beginning! Watch to see what happens next."
        
        else:
            # Generic engaging hook
            return "🎯 You're about to see something incredible. Make sure to watch until the end!"
    
    def _generate_content_summary(self, key_points: List[str], 
                                 highlights: List[Dict[str, Any]]) -> str:
        """Generate a summary of the video content."""
        summary_parts = []
        
        if key_points:
            summary_parts.append("In this video, we cover:")
            for i, point in enumerate(key_points[:3], 1):
                summary_parts.append(f"• {point}")
        
        if highlights:
            summary_parts.append(f"\n🎬 {len(highlights)} amazing moments you can't miss!")
        
        return '\n'.join(summary_parts) if summary_parts else "An incredible video you need to watch!"
    
    def _generate_timestamps_section(self, highlights: List[Dict[str, Any]]) -> str:
        """Generate timestamps section for description."""
        timestamp_parts = ["⏰ TIMESTAMPS:"]
        
        for highlight in highlights[:5]:
            timestamp_parts.append(f"{highlight['start']} - {highlight['caption']}")
        
        return '\n'.join(timestamp_parts)
    
    def _generate_call_to_action(self) -> str:
        """Generate call-to-action for description."""
        ctas = [
            "👍 SMASH that like button if this blew your mind!\n🔔 Subscribe for more incredible content!\n💬 Let me know what you think in the comments!",
            "🚀 If you enjoyed this, you'll LOVE what's coming next!\n✅ Subscribe and hit the bell for notifications!\n👇 Drop your thoughts below!",
            "💯 This was just the beginning! Subscribe for more!\n🔥 Like if this was worth your time!\n📝 Comment your favorite moment!"
        ]
        
        return random.choice(ctas)
    
    def _extract_key_points(self, text: str, viral_moments: List[Dict[str, Any]]) -> List[str]:
        """Extract key points from the video content."""
        key_points = []
        
        # Use viral moments as key points
        for moment in viral_moments[:3]:
            text_snippet = moment['text'][:80]
            if text_snippet not in key_points:
                key_points.append(text_snippet)
        
        # Extract sentences with high information content
        sentences = [s.strip() for s in text.split('.') if s.strip()]
        
        # Score sentences based on length and content
        scored_sentences = []
        for sentence in sentences:
            if 20 <= len(sentence) <= 100:  # Good length
                score = 0
                # Boost for numbers, questions, emotional words
                if re.search(r'\d+', sentence):
                    score += 1
                if '?' in sentence or '!' in sentence:
                    score += 1
                if any(word in sentence.lower() for word in ['amazing', 'incredible', 'important', 'key']):
                    score += 1
                
                scored_sentences.append((sentence, score))
        
        # Add top-scored sentences
        scored_sentences.sort(key=lambda x: x[1], reverse=True)
        for sentence, _ in scored_sentences[:3]:
            if sentence not in key_points:
                key_points.append(sentence)
        
        return key_points[:5]
    
    # Thumbnail generation methods
    
    def _generate_emotion_thumbnail(self, overall_sentiment: Dict[str, Any],
                                   viral_moments: List[Dict[str, Any]]) -> Dict[str, str]:
        """Generate emotion-based thumbnail concept."""
        compound = overall_sentiment.get('vader_compound', 0)
        
        if compound > 0.3:
            return {
                'concept': 'Excited/surprised face with bright colors',
                'overlay_text': 'AMAZING!',
                'style': 'Bright, energetic colors (yellow, orange, red)',
                'main_subject': 'Creator with excited expression, pointing or gesturing'
            }
        elif compound < -0.3:
            return {
                'concept': 'Shocked/concerned expression with dramatic lighting',
                'overlay_text': 'SHOCKING',
                'style': 'Dark, dramatic colors (red, black, white)',
                'main_subject': 'Creator with shocked expression, hands on face'
            }
        else:
            return {
                'concept': 'Intrigued/curious expression with question elements',
                'overlay_text': 'WATCH THIS',
                'style': 'Balanced colors with question mark elements',
                'main_subject': 'Creator with curious expression, finger to chin'
            }
    
    def _generate_text_thumbnail(self, highlights: List[Dict[str, Any]],
                                viral_moments: List[Dict[str, Any]]) -> Dict[str, str]:
        """Generate text-heavy thumbnail concept."""
        # Use the best viral moment or highlight for text
        text_content = "VIRAL"
        
        if viral_moments:
            moment_text = viral_moments[0]['text']
            words = moment_text.split()[:3]  # First 3 words
            text_content = ' '.join(words).upper()
        elif highlights:
            highlight_text = highlights[0]['caption']
            words = highlight_text.split()[:2]  # First 2 words
            text_content = ' '.join(words).upper()
        
        return {
            'concept': 'Bold text overlay with minimal background',
            'overlay_text': text_content,
            'style': 'High contrast (white text on dark background or vice versa)',
            'main_subject': 'Large, bold text taking up 60% of thumbnail space'
        }
    
    def _generate_comparison_thumbnail(self, transcript: Dict[str, Any],
                                     highlights: List[Dict[str, Any]]) -> Dict[str, str]:
        """Generate before/after or comparison thumbnail."""
        return {
            'concept': 'Split-screen showing before and after or two contrasting elements',
            'overlay_text': 'VS',
            'style': 'Clear division with contrasting colors on each side',
            'main_subject': 'Two distinct images or states with clear visual difference'
        }
    
    def _generate_mystery_thumbnail(self, viral_moments: List[Dict[str, Any]],
                                   transcript: Dict[str, Any]) -> Dict[str, str]:
        """Generate mystery/question-based thumbnail."""
        return {
            'concept': 'Mysterious or partially hidden subject with question elements',
            'overlay_text': 'WHAT?!',
            'style': 'Dark background with spotlight or question mark graphics',
            'main_subject': 'Partially obscured or silhouetted subject creating curiosity'
        }
    
    def _find_contrasting_title(self, primary_title: Dict[str, str],
                               other_titles: List[Dict[str, str]]) -> str:
        """Find a title that contrasts with the primary title."""
        primary_text = primary_title['text'].lower()
        
        # Look for different characteristics
        primary_has_question = '?' in primary_text
        primary_has_number = bool(re.search(r'\d+', primary_text))
        primary_has_caps = any(word.isupper() for word in primary_title['text'].split())
        
        for title in other_titles:
            title_text = title['text'].lower()
            
            # Find contrasting characteristics
            has_question = '?' in title_text
            has_number = bool(re.search(r'\d+', title_text))
            has_caps = any(word.isupper() for word in title['text'].split())
            
            # If it's different in at least 2 characteristics, use it
            differences = sum([
                primary_has_question != has_question,
                primary_has_number != has_number,
                primary_has_caps != has_caps
            ])
            
            if differences >= 2:
                return title['text']
        
        # If no contrasting title found, return the second-best
        return other_titles[0]['text'] if other_titles else primary_title['text']
    
    def _predict_ctr_improvement(self, title: Dict[str, str], 
                                thumbnail: Dict[str, str]) -> float:
        """Predict CTR improvement percentage."""
        base_improvement = 15.0  # Base improvement from optimization
        
        # Title factors
        title_text = title['text'].lower()
        if '?' in title_text:
            base_improvement += 5.0
        if any(word in title_text for word in ['shocking', 'amazing', 'incredible']):
            base_improvement += 3.0
        if re.search(r'\d+', title_text):
            base_improvement += 2.0
        
        # Thumbnail factors
        if 'bright' in thumbnail['style'].lower():
            base_improvement += 3.0
        if 'contrast' in thumbnail['style'].lower():
            base_improvement += 2.0
        
        # Click probability bonus
        click_prob = title['click_probability']
        if click_prob > 0.8:
            base_improvement += 5.0
        elif click_prob > 0.6:
            base_improvement += 2.0
        
        return min(base_improvement, 35.0)  # Cap at 35% improvement
    
    def _load_trending_keywords(self) -> List[str]:
        """Load current trending keywords (would connect to real API in production)."""
        return [
            'viral', 'trending', 'fyp', 'foryou', 'mustwatch', 'incredible', 
            'amazing', 'shocking', 'unbelievable', 'mindblowing', 'epic',
            'insane', 'crazy', 'wild', 'unexpected', 'secret', 'hidden',
            'truth', 'exposed', 'revealed', 'mystery', 'breakthrough'
        ]
    
    def _load_title_templates(self) -> List[str]:
        """Load title templates for different content types."""
        return [
            "This {topic} will change everything",
            "The {topic} nobody talks about",
            "Why {topic} is actually {adjective}",
            "The truth about {topic}",
            "{number} {topic} that will {verb} you",
            "What happens when {topic}",
            "The {topic} that broke the internet",
            "You won't believe this {topic}"
        ]
    
    def _load_thumbnail_concepts(self) -> List[Dict[str, str]]:
        """Load thumbnail concept templates."""
        return [
            {
                'type': 'emotional_reaction',
                'description': 'Creator with exaggerated facial expression',
                'colors': 'Bright, high-contrast colors'
            },
            {
                'type': 'text_overlay',
                'description': 'Bold text with minimal background',
                'colors': 'High contrast black/white or complementary colors'
            },
            {
                'type': 'before_after',
                'description': 'Split screen showing transformation',
                'colors': 'Contrasting colors for each side'
            },
            {
                'type': 'mystery',
                'description': 'Partially hidden subject with question elements',
                'colors': 'Dark with spotlight or bright accent colors'
            }
        ]