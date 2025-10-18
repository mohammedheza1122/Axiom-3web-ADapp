# Video Content Growth and Optimization System

An AI-powered system for analyzing and optimizing video content for YouTube and TikTok creators to organically increase watch time and subscribers through intelligent video analysis and enhancement.

## 🎯 Features

### Core Capabilities
- **Video Processing & Transcription**: Automatic speech-to-text using OpenAI Whisper
- **Sentiment & Emotional Analysis**: Detect excitement, tension, humor, and surprise moments
- **Viral Highlights Extraction**: Identify 3-5 short clips with highest viral potential
- **Content Optimization**: Generate optimized titles, descriptions, and tags
- **A/B Testing Recommendations**: Statistical A/B test plans for titles and thumbnails
- **Platform Integration**: YouTube and TikTok API support

### Analysis Features
- Audio energy detection for engagement peaks
- Visual scene change analysis
- Emotional arc mapping throughout video
- Competitor content analysis
- Trending hashtag recommendations
- Optimal posting time suggestions

## 🚀 Quick Start

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd video-optimizer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up API credentials (optional):
   - YouTube: Download OAuth2 credentials from Google Cloud Console
   - TikTok: Obtain API access (requires approval)

### Basic Usage

#### Process a Local Video File
```bash
python video_optimizer_cli.py process-file video.mp4 --output results.json
```

#### Process a YouTube Video
```bash
python video_optimizer_cli.py process-youtube "https://youtube.com/watch?v=VIDEO_ID" --output results.json
```

#### Analyze Competitor Content
```bash
python video_optimizer_cli.py analyze-competitors "tech reviews" "gadget unboxing" --platform youtube
```

#### Create A/B Test Plan
```bash
python video_optimizer_cli.py create-ab-test results.json --test-type title_thumbnail --output test_plan.json
```

## 📊 Output Format

The system generates a structured JSON output with the following format:

```json
{
  "transcript": "Full video transcript...",
  "sentiment_summary": "The video has an overall positive tone with sentiment improving throughout...",
  "highlights": [
    {
      "start": "00:01:15",
      "end": "00:01:45", 
      "caption": "Amazing moment that will surprise you",
      "mini_script": "You won't believe this: Amazing moment that will surprise you...",
      "virality_score": 0.87,
      "best_platform": "TikTok/Instagram Reels"
    }
  ],
  "titles": [
    {
      "text": "This AMAZING Discovery Will Change Everything!",
      "click_probability": 0.87
    }
  ],
  "description": "🔥 This video will blow your mind! In this video, we cover...",
  "tags": ["amazing", "discovery", "viral", "trending"],
  "thumbnails": [
    {
      "concept": "Excited/surprised face with bright colors",
      "overlay_text": "AMAZING!",
      "style": "Bright, energetic colors (yellow, orange, red)"
    }
  ],
  "ab_test": {
    "title_a": "This AMAZING Discovery Will Change Everything!",
    "title_b": "Why This Discovery Is Actually Incredible",
    "thumbnail_a": "Excited/surprised face with bright colors", 
    "thumbnail_b": "Bold text overlay with minimal background",
    "expected_ctr_gain": "23.5%"
  }
}
```

## 🔧 Advanced Configuration

### Whisper Model Selection
Choose transcription accuracy vs speed:
```bash
# Fast but less accurate
python video_optimizer_cli.py process-file video.mp4 --whisper-model tiny

# Balanced (default)
python video_optimizer_cli.py process-file video.mp4 --whisper-model base

# Most accurate but slower
python video_optimizer_cli.py process-file video.mp4 --whisper-model large
```

### Custom Highlight Duration
```python
from video_optimizer.analysis.highlights_extractor import HighlightsExtractor

extractor = HighlightsExtractor(min_clip_duration=15, max_clip_duration=90)
highlights = extractor.extract_highlights(video_analysis, sentiment_analysis, num_highlights=8)
```

### Advanced Sentiment Analysis
```python
from video_optimizer.analysis.sentiment_analyzer import SentimentAnalyzer

# Enable transformer models for better accuracy
analyzer = SentimentAnalyzer(use_transformers=True)
sentiment_results = analyzer.analyze_transcript(transcript_data, audio_features)
```

## 📚 API Documentation

### Core Classes

#### VideoProcessor
Handles video file processing and transcription:
```python
from video_optimizer.core.video_processor import VideoProcessor

processor = VideoProcessor(whisper_model="base")
results = processor.process_video("path/to/video.mp4")
```

#### SentimentAnalyzer  
Analyzes emotional content and engagement:
```python
from video_optimizer.analysis.sentiment_analyzer import SentimentAnalyzer

analyzer = SentimentAnalyzer()
sentiment = analyzer.analyze_transcript(transcript_data, audio_features)
```

#### HighlightsExtractor
Extracts viral-potential clips:
```python
from video_optimizer.analysis.highlights_extractor import HighlightsExtractor

extractor = HighlightsExtractor()
highlights = extractor.extract_highlights(video_analysis, sentiment_analysis)
```

#### ContentOptimizer
Generates optimized titles, descriptions, and tags:
```python
from video_optimizer.core.content_optimizer import ContentOptimizer

optimizer = ContentOptimizer()
content = optimizer.optimize_content(video_analysis, sentiment_analysis, highlights)
```

### API Integration

#### YouTube API Setup
1. Create project in Google Cloud Console
2. Enable YouTube Data API v3
3. Create OAuth2 credentials
4. Download credentials JSON file

```python
from video_optimizer.api.youtube_client import YouTubeClient

client = YouTubeClient('path/to/credentials.json')
client.authenticate()
metadata = client.get_video_metadata('VIDEO_ID')
```

#### TikTok API Setup
Note: TikTok API requires approval and has limited access.

```python
from video_optimizer.api.tiktok_client import TikTokClient

client = TikTokClient(access_token='YOUR_TOKEN')
tips = client.generate_tiktok_optimization_tips(video_analysis)
```

## 🧪 A/B Testing

### Creating Test Plans
```python
from video_optimizer.utils.ab_test_optimizer import ABTestOptimizer

optimizer = ABTestOptimizer()

# Title A/B test
title_test = optimizer.create_ab_test_plan(optimization_results, test_type='title')

# Combined title + thumbnail test  
combined_test = optimizer.create_ab_test_plan(optimization_results, test_type='title_thumbnail')
```

### Analyzing Results
```python
test_results = {
    'test_id': 'TEST_20231201_ABCD',
    'test_type': 'title_ab_test',
    'results': {
        'variant_a': {'impressions': 1000, 'clicks': 50},
        'variant_b': {'impressions': 1000, 'clicks': 65}
    }
}

analysis = optimizer.analyze_test_results(test_results)
print(f"Winner: {analysis['winner']}")
print(f"Confidence: {analysis['confidence_level']}")
```

## 📈 Performance Optimization

### Processing Large Videos
For videos longer than 10 minutes:
1. Use smaller Whisper models (`tiny` or `base`) for faster processing
2. Consider processing in segments
3. Increase system RAM for better performance

### Batch Processing
```python
import os
from video_optimizer_cli import VideoOptimizerCLI

cli = VideoOptimizerCLI()

for video_file in os.listdir('videos/'):
    if video_file.endswith('.mp4'):
        results = cli.process_video_file(f'videos/{video_file}')
        # Process results...
```

## 🔍 Troubleshooting

### Common Issues

#### "Whisper model failed to load"
- Ensure sufficient disk space (models are 100MB-3GB)
- Check internet connection for initial download
- Try smaller model size

#### "YouTube API authentication failed"
- Verify credentials file path and format
- Check API quotas in Google Cloud Console
- Ensure YouTube Data API v3 is enabled

#### "Video file not found or corrupted"
- Verify file path and permissions
- Check video format compatibility (MP4, AVI, MOV supported)
- Ensure video has audio track for transcription

#### "Insufficient memory for processing"
- Use smaller Whisper model
- Process shorter video segments
- Increase system RAM or swap space

### Performance Tips
- Use SSD storage for faster video processing
- Close other applications during processing
- Use `base` Whisper model for balanced speed/accuracy
- Process videos during off-peak hours for API calls

## 🤝 Contributing

### Development Setup
```bash
# Clone repository
git clone <repository-url>
cd video-optimizer

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements.txt
pip install -e .

# Run tests
python -m pytest tests/
```

### Code Style
- Follow PEP 8 style guidelines
- Use type hints for function parameters
- Add docstrings for all public methods
- Include unit tests for new features

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- OpenAI Whisper for speech-to-text capabilities
- Hugging Face Transformers for sentiment analysis models  
- Google YouTube API for video metadata access
- TikTok API for platform-specific optimization

## 📞 Support

For issues, questions, or feature requests:
1. Check the troubleshooting section above
2. Search existing GitHub issues
3. Create a new issue with detailed description
4. Include system information and error logs

---

**Made with ❤️ for content creators looking to grow their audience organically**