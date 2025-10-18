// API utilities for YouTube and TikTok integration

const YOUTUBE_API_BASE = 'https://www.googleapis.com/youtube/v3';
const TIKTOK_API_BASE = 'https://open-api.tiktok.com';

// YouTube API functions
export const YouTubeAPI = {
  // Get video details by URL or video ID
  async getVideoDetails(videoUrl, apiKey) {
    try {
      const videoId = this.extractVideoId(videoUrl);
      if (!videoId) {
        throw new Error('Invalid YouTube URL');
      }

      const response = await fetch(
        `${YOUTUBE_API_BASE}/videos?part=snippet,statistics,contentDetails&id=${videoId}&key=${apiKey}`
      );

      if (!response.ok) {
        throw new Error(`YouTube API error: ${response.status}`);
      }

      const data = await response.json();
      return this.formatVideoData(data.items[0]);
    } catch (error) {
      console.error('YouTube API Error:', error);
      throw error;
    }
  },

  // Extract video ID from YouTube URL
  extractVideoId(url) {
    const regex = /(?:youtube\.com\/(?:[^\/]+\/.+\/|(?:v|e(?:mbed)?)\/|.*[?&]v=)|youtu\.be\/)([^"&?\/\s]{11})/;
    const match = url.match(regex);
    return match ? match[1] : null;
  },

  // Format YouTube API response
  formatVideoData(videoData) {
    return {
      id: videoData.id,
      title: videoData.snippet.title,
      description: videoData.snippet.description,
      thumbnail: videoData.snippet.thumbnails.maxres?.url || videoData.snippet.thumbnails.high?.url,
      duration: this.parseDuration(videoData.contentDetails.duration),
      viewCount: parseInt(videoData.statistics.viewCount),
      likeCount: parseInt(videoData.statistics.likeCount || 0),
      commentCount: parseInt(videoData.statistics.commentCount || 0),
      publishedAt: videoData.snippet.publishedAt,
      channelTitle: videoData.snippet.channelTitle,
      tags: videoData.snippet.tags || []
    };
  },

  // Parse ISO 8601 duration to seconds
  parseDuration(duration) {
    const match = duration.match(/PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?/);
    if (!match) return 0;
    
    const hours = parseInt(match[1] || 0);
    const minutes = parseInt(match[2] || 0);
    const seconds = parseInt(match[3] || 0);
    
    return hours * 3600 + minutes * 60 + seconds;
  },

  // Get video analytics (requires OAuth)
  async getVideoAnalytics(videoId, accessToken) {
    try {
      const response = await fetch(
        `${YOUTUBE_API_BASE}/videos?part=statistics&id=${videoId}&access_token=${accessToken}`
      );

      if (!response.ok) {
        throw new Error(`YouTube Analytics API error: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error('YouTube Analytics API Error:', error);
      throw error;
    }
  }
};

// TikTok API functions
export const TikTokAPI = {
  // Get video details by URL
  async getVideoDetails(videoUrl, accessToken) {
    try {
      const videoId = this.extractVideoId(videoUrl);
      if (!videoId) {
        throw new Error('Invalid TikTok URL');
      }

      const response = await fetch(
        `${TIKTOK_API_BASE}/video/query/?video_id=${videoId}`,
        {
          headers: {
            'Authorization': `Bearer ${accessToken}`,
            'Content-Type': 'application/json'
          }
        }
      );

      if (!response.ok) {
        throw new Error(`TikTok API error: ${response.status}`);
      }

      const data = await response.json();
      return this.formatVideoData(data.data);
    } catch (error) {
      console.error('TikTok API Error:', error);
      throw error;
    }
  },

  // Extract video ID from TikTok URL
  extractVideoId(url) {
    const regex = /tiktok\.com\/@[\w.-]+\/video\/(\d+)/;
    const match = url.match(regex);
    return match ? match[1] : null;
  },

  // Format TikTok API response
  formatVideoData(videoData) {
    return {
      id: videoData.id,
      title: videoData.title || 'TikTok Video',
      description: videoData.description || '',
      thumbnail: videoData.cover_image_url,
      duration: videoData.duration,
      viewCount: videoData.view_count,
      likeCount: videoData.like_count,
      commentCount: videoData.comment_count,
      shareCount: videoData.share_count,
      publishedAt: videoData.create_time,
      author: videoData.author,
      hashtags: videoData.hashtags || []
    };
  }
};

// OAuth utilities
export const OAuthUtils = {
  // Generate YouTube OAuth URL
  getYouTubeAuthURL(clientId, redirectUri, scopes = ['https://www.googleapis.com/auth/youtube.readonly']) {
    const params = new URLSearchParams({
      client_id: clientId,
      redirect_uri: redirectUri,
      response_type: 'code',
      scope: scopes.join(' '),
      access_type: 'offline',
      prompt: 'consent'
    });

    return `https://accounts.google.com/o/oauth2/v2/auth?${params.toString()}`;
  },

  // Generate TikTok OAuth URL
  getTikTokAuthURL(clientKey, redirectUri, scopes = ['user.info.basic', 'video.list']) {
    const params = new URLSearchParams({
      client_key: clientKey,
      scope: scopes.join(','),
      response_type: 'code',
      redirect_uri: redirectUri
    });

    return `https://www.tiktok.com/auth/authorize/?${params.toString()}`;
  },

  // Exchange authorization code for access token (YouTube)
  async exchangeYouTubeCode(code, clientId, clientSecret, redirectUri) {
    try {
      const response = await fetch('https://oauth2.googleapis.com/token', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded'
        },
        body: new URLSearchParams({
          client_id: clientId,
          client_secret: clientSecret,
          code: code,
          grant_type: 'authorization_code',
          redirect_uri: redirectUri
        })
      });

      if (!response.ok) {
        throw new Error(`OAuth token exchange failed: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error('YouTube OAuth Error:', error);
      throw error;
    }
  },

  // Exchange authorization code for access token (TikTok)
  async exchangeTikTokCode(code, clientKey, clientSecret, redirectUri) {
    try {
      const response = await fetch('https://open-api.tiktok.com/oauth/access_token/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          client_key: clientKey,
          client_secret: clientSecret,
          code: code,
          grant_type: 'authorization_code',
          redirect_uri: redirectUri
        })
      });

      if (!response.ok) {
        throw new Error(`TikTok OAuth token exchange failed: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error('TikTok OAuth Error:', error);
      throw error;
    }
  }
};

// Video processing utilities
export const VideoProcessor = {
  // Extract audio from video file for transcription
  async extractAudio(videoFile) {
    return new Promise((resolve, reject) => {
      const video = document.createElement('video');
      const audioContext = new (window.AudioContext || window.webkitAudioContext)();
      
      video.src = URL.createObjectURL(videoFile);
      video.addEventListener('loadedmetadata', () => {
        // This is a simplified version - in production, you'd use Web Audio API
        // or send the file to a backend service for audio extraction
        resolve({
          duration: video.duration,
          audioUrl: video.src // Simplified - would be actual audio extraction
        });
      });
      
      video.addEventListener('error', reject);
    });
  },

  // Generate video thumbnail
  async generateThumbnail(videoFile, timeOffset = 0) {
    return new Promise((resolve, reject) => {
      const video = document.createElement('video');
      const canvas = document.createElement('canvas');
      const ctx = canvas.getContext('2d');
      
      video.src = URL.createObjectURL(videoFile);
      video.currentTime = timeOffset;
      
      video.addEventListener('loadeddata', () => {
        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;
        ctx.drawImage(video, 0, 0);
        
        canvas.toBlob(resolve, 'image/jpeg', 0.8);
      });
      
      video.addEventListener('error', reject);
    });
  }
};

// Error handling utilities
export const ErrorHandler = {
  handleAPIError(error, platform) {
    const errorMessages = {
      youtube: {
        403: 'YouTube API quota exceeded or access denied',
        404: 'Video not found or private',
        400: 'Invalid request parameters'
      },
      tiktok: {
        403: 'TikTok API access denied or rate limited',
        404: 'Video not found or private',
        400: 'Invalid request parameters'
      }
    };

    const status = error.status || error.response?.status;
    const message = errorMessages[platform]?.[status] || error.message || 'Unknown API error';
    
    return {
      platform,
      status,
      message,
      originalError: error
    };
  }
};

export default {
  YouTubeAPI,
  TikTokAPI,
  OAuthUtils,
  VideoProcessor,
  ErrorHandler
};