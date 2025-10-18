// API configuration and environment variables

const API_CONFIG = {
  // YouTube API Configuration
  youtube: {
    apiKey: process.env.REACT_APP_YOUTUBE_API_KEY || '',
    clientId: process.env.REACT_APP_YOUTUBE_CLIENT_ID || '',
    clientSecret: process.env.REACT_APP_YOUTUBE_CLIENT_SECRET || '',
    redirectUri: process.env.REACT_APP_YOUTUBE_REDIRECT_URI || 'http://localhost:3000/auth/youtube/callback',
    scopes: [
      'https://www.googleapis.com/auth/youtube.readonly',
      'https://www.googleapis.com/auth/youtube.force-ssl'
    ]
  },

  // TikTok API Configuration
  tiktok: {
    clientKey: process.env.REACT_APP_TIKTOK_CLIENT_KEY || '',
    clientSecret: process.env.REACT_APP_TIKTOK_CLIENT_SECRET || '',
    redirectUri: process.env.REACT_APP_TIKTOK_REDIRECT_URI || 'http://localhost:3000/auth/tiktok/callback',
    scopes: [
      'user.info.basic',
      'video.list',
      'video.publish'
    ]
  },

  // Video Processing Configuration
  video: {
    maxFileSize: 500 * 1024 * 1024, // 500MB
    allowedFormats: ['mp4', 'mov', 'avi', 'mkv', 'webm'],
    thumbnailTimeOffset: 5, // seconds
    transcriptionLanguage: 'en-US'
  },

  // AI Analysis Configuration
  analysis: {
    sentimentAnalysisEnabled: true,
    emotionDetectionEnabled: true,
    highlightDetectionEnabled: true,
    thumbnailGenerationEnabled: true,
    abTestingEnabled: true
  },

  // Export Configuration
  export: {
    supportedFormats: ['json', 'markdown', 'csv'],
    maxExportSize: 10 * 1024 * 1024, // 10MB
    includeMetadata: true
  }
};

// Environment validation
export const validateEnvironment = () => {
  const errors = [];

  if (!API_CONFIG.youtube.apiKey && !API_CONFIG.youtube.clientId) {
    errors.push('YouTube API key or OAuth credentials not configured');
  }

  if (!API_CONFIG.tiktok.clientKey) {
    errors.push('TikTok API credentials not configured');
  }

  return {
    isValid: errors.length === 0,
    errors
  };
};

// Feature flags
export const FEATURES = {
  YOUTUBE_INTEGRATION: !!API_CONFIG.youtube.apiKey || !!API_CONFIG.youtube.clientId,
  TIKTOK_INTEGRATION: !!API_CONFIG.tiktok.clientKey,
  OAUTH_AUTHENTICATION: !!(API_CONFIG.youtube.clientId && API_CONFIG.tiktok.clientKey),
  VIDEO_UPLOAD: true,
  AI_ANALYSIS: true,
  THUMBNAIL_GENERATION: true,
  AB_TESTING: true,
  EXPORT_FUNCTIONALITY: true
};

// API endpoints
export const ENDPOINTS = {
  youtube: {
    base: 'https://www.googleapis.com/youtube/v3',
    oauth: 'https://accounts.google.com/o/oauth2/v2/auth',
    token: 'https://oauth2.googleapis.com/token'
  },
  tiktok: {
    base: 'https://open-api.tiktok.com',
    oauth: 'https://www.tiktok.com/auth/authorize/',
    token: 'https://open-api.tiktok.com/oauth/access_token/'
  },
  transcription: {
    // This would be your backend service for transcription
    base: process.env.REACT_APP_TRANSCRIPTION_SERVICE_URL || 'http://localhost:8000/api'
  },
  analysis: {
    // This would be your backend service for AI analysis
    base: process.env.REACT_APP_ANALYSIS_SERVICE_URL || 'http://localhost:8000/api'
  }
};

// Default values for development
export const DEFAULTS = {
  video: {
    title: 'Untitled Video',
    description: 'No description available',
    duration: 0,
    thumbnail: '/default-thumbnail.jpg'
  },
  analysis: {
    transcript: 'Transcription not available',
    sentiment: 'neutral',
    highlights: [],
    engagementScore: 0.5
  },
  optimization: {
    titles: ['Click-worthy title'],
    description: 'Engaging description with call-to-action',
    tags: ['video', 'content'],
    thumbnails: []
  }
};

export default API_CONFIG;