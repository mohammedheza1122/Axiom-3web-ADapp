"""
Video Content Growth and Optimization System
==========================================

A comprehensive AI-powered system for analyzing and optimizing video content
for YouTube and TikTok creators to increase watch time and subscribers.

Main Features:
- Video transcription and analysis
- Sentiment and emotional energy detection
- Viral highlights extraction
- Content optimization (titles, descriptions, tags)
- A/B testing recommendations
- YouTube and TikTok API integrations
"""

__version__ = "1.0.0"
__author__ = "Video Optimizer AI"

from .core.video_processor import VideoProcessor
from .core.content_optimizer import ContentOptimizer
from .analysis.sentiment_analyzer import SentimentAnalyzer
from .analysis.highlights_extractor import HighlightsExtractor
from .api.youtube_client import YouTubeClient
from .api.tiktok_client import TikTokClient

__all__ = [
    'VideoProcessor',
    'ContentOptimizer', 
    'SentimentAnalyzer',
    'HighlightsExtractor',
    'YouTubeClient',
    'TikTokClient'
]