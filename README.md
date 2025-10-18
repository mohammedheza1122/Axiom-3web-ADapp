# Video Content Optimizer

AI-powered video content analysis and optimization tool for YouTube and TikTok creators. Increase watch time, subscribers, and engagement through intelligent video analysis and enhancement.

## Features

### 🎯 Core Functionality
- **Video Analysis**: Automatic transcription, sentiment analysis, and engagement detection
- **Highlight Extraction**: AI-powered identification of viral moments and short clips
- **Content Optimization**: Generate high-CTR titles, descriptions, and tags
- **Thumbnail Generation**: Create A/B test-ready thumbnail concepts
- **A/B Testing**: Comprehensive testing strategy with performance predictions

### 📊 AI-Powered Analysis
- Speech-to-text transcription
- Sentiment and emotional energy analysis
- Engagement peak detection
- Audio energy shift analysis
- Visual scene cut detection
- Retention segment identification

### 🚀 Content Optimization
- 8-10 optimized title suggestions with CTR predictions
- Engaging YouTube descriptions with call-to-action
- SEO-optimized tags and hashtags
- Multiple thumbnail concepts with style recommendations
- A/B test configuration and recommendations

### 📱 Platform Integration
- YouTube API integration (OAuth + direct URL)
- TikTok API integration (OAuth + direct URL)
- Local video file upload and processing
- Cross-platform optimization strategies

## Quick Start

### Prerequisites
- Node.js 16+ 
- npm or yarn
- YouTube API key (optional)
- TikTok API credentials (optional)

### Installation

1. **Clone and install dependencies**
```bash
npm install
```

2. **Set up environment variables**
Create a `.env.local` file in the root directory:
```env
# YouTube API (optional)
REACT_APP_YOUTUBE_API_KEY=your_youtube_api_key
REACT_APP_YOUTUBE_CLIENT_ID=your_youtube_client_id
REACT_APP_YOUTUBE_CLIENT_SECRET=your_youtube_client_secret

# TikTok API (optional)
REACT_APP_TIKTOK_CLIENT_KEY=your_tiktok_client_key
REACT_APP_TIKTOK_CLIENT_SECRET=your_tiktok_client_secret

# Backend services (optional)
REACT_APP_TRANSCRIPTION_SERVICE_URL=http://localhost:8000/api
REACT_APP_ANALYSIS_SERVICE_URL=http://localhost:8000/api
```

3. **Start the development server**
```bash
npm run dev
```

4. **Open your browser**
Navigate to `http://localhost:3000`

## Usage

### 1. Upload Video
- **File Upload**: Drag and drop video files (MP4, MOV, AVI, MKV, WebM)
- **YouTube URL**: Paste YouTube video links for analysis
- **TikTok URL**: Paste TikTok video links for analysis

### 2. AI Analysis
The system automatically:
- Transcribes audio content
- Analyzes sentiment and emotional energy
- Detects engagement peaks and high-retention segments
- Identifies viral moments and key highlights

### 3. Extract Highlights
- Review AI-identified viral moments
- Select highlights for short-form content
- Generate mini-scripts for each highlight
- Preview and customize short clips

### 4. Optimize Content
- Get 8-10 high-CTR title suggestions
- Generate engaging descriptions with CTAs
- Receive SEO-optimized tags and hashtags
- Access performance predictions for each option

### 5. Create Thumbnails
- Choose from AI-generated thumbnail concepts
- Customize text overlays and styles
- Get CTR predictions for each design
- Prepare A/B test configurations

### 6. A/B Testing
- Receive recommended test configurations
- Get performance predictions and rationale
- Export results for implementation
- Track and analyze test outcomes

## API Integration

### YouTube API Setup
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable YouTube Data API v3
4. Create credentials (API key or OAuth 2.0)
5. Add credentials to environment variables

### TikTok API Setup
1. Go to [TikTok for Developers](https://developers.tiktok.com/)
2. Create a new app
3. Get your client key and secret
4. Add credentials to environment variables

## Output Format

The system generates structured JSON output:

```json
{
  "transcript": "Full video transcription...",
  "sentiment_summary": "Analysis of emotional tone and energy...",
  "highlights": [
    {
      "start": "00:01:15",
      "end": "00:01:45", 
      "caption": "Key moment description",
      "mini_script": "Script for short-form content"
    }
  ],
  "titles": [
    {
      "text": "Optimized title",
      "click_probability": 0.87
    }
  ],
  "description": "Engaging description with CTA...",
  "tags": ["tag1", "tag2", "tag3"],
  "thumbnails": [
    {
      "concept": "Thumbnail concept name",
      "overlay_text": "Text overlay",
      "style": "Visual style description"
    }
  ],
  "ab_test": {
    "title_a": "Test title A",
    "title_b": "Test title B", 
    "thumbnail_a": "Thumbnail concept A",
    "thumbnail_b": "Thumbnail concept B",
    "expected_ctr_gain": "12-18%"
  }
}
```

## Technology Stack

- **Frontend**: React 18, Next.js, Tailwind CSS
- **UI Components**: Framer Motion, Lucide React
- **Video Processing**: React Player, Web Audio API
- **API Integration**: Axios, OAuth 2.0
- **State Management**: React Hooks
- **Styling**: Tailwind CSS with custom animations

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For questions or support, please open an issue on GitHub or contact the development team.

---

**Note**: This tool is designed to help creators optimize their content organically while following platform policies. Always ensure compliance with YouTube and TikTok community guidelines.
