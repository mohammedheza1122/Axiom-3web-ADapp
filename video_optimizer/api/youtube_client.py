"""
YouTube API Client Module
========================

Handles YouTube API integration for fetching video metadata, analytics,
and uploading optimized content.
"""

import logging
from typing import Dict, List, Tuple, Any, Optional
import os
from googleapiclient.discovery import build
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
import json
from datetime import datetime, timedelta

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class YouTubeClient:
    """
    YouTube API client for fetching video data and analytics.
    Handles OAuth authentication and API requests.
    """
    
    # YouTube API scopes
    SCOPES = [
        'https://www.googleapis.com/auth/youtube.readonly',
        'https://www.googleapis.com/auth/youtube.upload',
        'https://www.googleapis.com/auth/youtube.force-ssl',
        'https://www.googleapis.com/auth/youtubepartner'
    ]
    
    def __init__(self, credentials_file: Optional[str] = None, token_file: Optional[str] = None):
        """
        Initialize YouTube client.
        
        Args:
            credentials_file: Path to OAuth2 credentials JSON file
            token_file: Path to store/load access tokens
        """
        self.credentials_file = credentials_file or 'youtube_credentials.json'
        self.token_file = token_file or 'youtube_token.json'
        self.service = None
        self.credentials = None
        
    def authenticate(self) -> bool:
        """
        Authenticate with YouTube API using OAuth2.
        
        Returns:
            True if authentication successful, False otherwise
        """
        try:
            # Load existing token if available
            if os.path.exists(self.token_file):
                self.credentials = Credentials.from_authorized_user_file(self.token_file, self.SCOPES)
            
            # If no valid credentials, initiate OAuth flow
            if not self.credentials or not self.credentials.valid:
                if self.credentials and self.credentials.expired and self.credentials.refresh_token:
                    logger.info("Refreshing YouTube API credentials...")
                    self.credentials.refresh(Request())
                else:
                    if not os.path.exists(self.credentials_file):
                        logger.error(f"Credentials file not found: {self.credentials_file}")
                        logger.info("Please download OAuth2 credentials from Google Cloud Console")
                        return False
                    
                    logger.info("Starting YouTube API OAuth flow...")
                    flow = InstalledAppFlow.from_client_secrets_file(self.credentials_file, self.SCOPES)
                    self.credentials = flow.run_local_server(port=0)
                
                # Save credentials for next run
                with open(self.token_file, 'w') as token:
                    token.write(self.credentials.to_json())
            
            # Build YouTube service
            self.service = build('youtube', 'v3', credentials=self.credentials)
            logger.info("YouTube API authentication successful")
            return True
            
        except Exception as e:
            logger.error(f"YouTube API authentication failed: {e}")
            return False
    
    def get_video_metadata(self, video_id: str) -> Dict[str, Any]:
        """
        Fetch comprehensive metadata for a YouTube video.
        
        Args:
            video_id: YouTube video ID
            
        Returns:
            Dictionary containing video metadata
        """
        if not self.service:
            logger.error("YouTube service not authenticated")
            return {}
        
        try:
            logger.info(f"Fetching metadata for video: {video_id}")
            
            # Get video details
            video_response = self.service.videos().list(
                part='snippet,statistics,contentDetails,status,topicDetails',
                id=video_id
            ).execute()
            
            if not video_response['items']:
                logger.error(f"Video not found: {video_id}")
                return {}
            
            video = video_response['items'][0]
            
            # Parse video metadata
            metadata = {
                'video_id': video_id,
                'title': video['snippet']['title'],
                'description': video['snippet']['description'],
                'channel_id': video['snippet']['channelId'],
                'channel_title': video['snippet']['channelTitle'],
                'published_at': video['snippet']['publishedAt'],
                'tags': video['snippet'].get('tags', []),
                'category_id': video['snippet']['categoryId'],
                'default_language': video['snippet'].get('defaultLanguage'),
                'duration': video['contentDetails']['duration'],
                'definition': video['contentDetails']['definition'],
                'caption': video['contentDetails']['caption'],
                'privacy_status': video['status']['privacyStatus'],
                'upload_status': video['status']['uploadStatus'],
                'statistics': {
                    'view_count': int(video['statistics'].get('viewCount', 0)),
                    'like_count': int(video['statistics'].get('likeCount', 0)),
                    'comment_count': int(video['statistics'].get('commentCount', 0)),
                    'favorite_count': int(video['statistics'].get('favoriteCount', 0))
                },
                'topic_details': video.get('topicDetails', {}),
                'thumbnails': video['snippet']['thumbnails']
            }
            
            logger.info(f"Successfully fetched metadata for: {metadata['title']}")
            return metadata
            
        except Exception as e:
            logger.error(f"Error fetching video metadata: {e}")
            return {}
    
    def get_video_analytics(self, video_id: str, days_back: int = 30) -> Dict[str, Any]:
        """
        Fetch analytics data for a YouTube video.
        
        Args:
            video_id: YouTube video ID
            days_back: Number of days back to fetch analytics
            
        Returns:
            Dictionary containing analytics data
        """
        if not self.service:
            logger.error("YouTube service not authenticated")
            return {}
        
        try:
            logger.info(f"Fetching analytics for video: {video_id}")
            
            # Calculate date range
            end_date = datetime.now().date()
            start_date = end_date - timedelta(days=days_back)
            
            # Get analytics data using YouTube Analytics API
            # Note: This requires YouTube Analytics API to be enabled
            analytics_response = self.service.reports().query(
                ids='channel==MINE',
                startDate=start_date.strftime('%Y-%m-%d'),
                endDate=end_date.strftime('%Y-%m-%d'),
                metrics='views,estimatedMinutesWatched,averageViewDuration,subscribersGained,likes,dislikes,comments,shares',
                dimensions='video',
                filters=f'video=={video_id}'
            ).execute()
            
            analytics = {
                'video_id': video_id,
                'date_range': {
                    'start': start_date.strftime('%Y-%m-%d'),
                    'end': end_date.strftime('%Y-%m-%d')
                },
                'metrics': {}
            }
            
            if 'rows' in analytics_response and analytics_response['rows']:
                row = analytics_response['rows'][0]
                headers = [header['name'] for header in analytics_response['columnHeaders']]
                
                for i, header in enumerate(headers):
                    if i < len(row) and header != 'video':
                        analytics['metrics'][header] = row[i]
            
            logger.info("Successfully fetched video analytics")
            return analytics
            
        except Exception as e:
            logger.error(f"Error fetching video analytics: {e}")
            # Return empty analytics if API not available
            return {
                'video_id': video_id,
                'error': 'Analytics API not available or not enabled',
                'metrics': {}
            }
    
    def get_channel_info(self, channel_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Get channel information.
        
        Args:
            channel_id: Channel ID (if None, gets authenticated user's channel)
            
        Returns:
            Dictionary containing channel information
        """
        if not self.service:
            logger.error("YouTube service not authenticated")
            return {}
        
        try:
            if channel_id:
                channels_response = self.service.channels().list(
                    part='snippet,statistics,contentDetails',
                    id=channel_id
                ).execute()
            else:
                channels_response = self.service.channels().list(
                    part='snippet,statistics,contentDetails',
                    mine=True
                ).execute()
            
            if not channels_response['items']:
                logger.error("Channel not found")
                return {}
            
            channel = channels_response['items'][0]
            
            channel_info = {
                'channel_id': channel['id'],
                'title': channel['snippet']['title'],
                'description': channel['snippet']['description'],
                'published_at': channel['snippet']['publishedAt'],
                'thumbnails': channel['snippet']['thumbnails'],
                'statistics': {
                    'view_count': int(channel['statistics'].get('viewCount', 0)),
                    'subscriber_count': int(channel['statistics'].get('subscriberCount', 0)),
                    'video_count': int(channel['statistics'].get('videoCount', 0))
                },
                'uploads_playlist_id': channel['contentDetails']['relatedPlaylists']['uploads']
            }
            
            logger.info(f"Successfully fetched channel info: {channel_info['title']}")
            return channel_info
            
        except Exception as e:
            logger.error(f"Error fetching channel info: {e}")
            return {}
    
    def get_video_comments(self, video_id: str, max_results: int = 100) -> List[Dict[str, Any]]:
        """
        Fetch comments for a video.
        
        Args:
            video_id: YouTube video ID
            max_results: Maximum number of comments to fetch
            
        Returns:
            List of comment dictionaries
        """
        if not self.service:
            logger.error("YouTube service not authenticated")
            return []
        
        try:
            logger.info(f"Fetching comments for video: {video_id}")
            
            comments = []
            next_page_token = None
            
            while len(comments) < max_results:
                request = self.service.commentThreads().list(
                    part='snippet',
                    videoId=video_id,
                    maxResults=min(100, max_results - len(comments)),
                    order='relevance',
                    pageToken=next_page_token
                )
                
                response = request.execute()
                
                for item in response['items']:
                    comment = item['snippet']['topLevelComment']['snippet']
                    comments.append({
                        'comment_id': item['id'],
                        'text': comment['textDisplay'],
                        'author': comment['authorDisplayName'],
                        'published_at': comment['publishedAt'],
                        'like_count': comment['likeCount'],
                        'reply_count': item['snippet']['totalReplyCount']
                    })
                
                next_page_token = response.get('nextPageToken')
                if not next_page_token:
                    break
            
            logger.info(f"Fetched {len(comments)} comments")
            return comments
            
        except Exception as e:
            logger.error(f"Error fetching comments: {e}")
            return []
    
    def search_videos(self, query: str, max_results: int = 50) -> List[Dict[str, Any]]:
        """
        Search for videos on YouTube.
        
        Args:
            query: Search query
            max_results: Maximum number of results
            
        Returns:
            List of video search results
        """
        if not self.service:
            logger.error("YouTube service not authenticated")
            return []
        
        try:
            logger.info(f"Searching for videos: {query}")
            
            search_response = self.service.search().list(
                q=query,
                part='id,snippet',
                maxResults=max_results,
                type='video',
                order='relevance'
            ).execute()
            
            videos = []
            for item in search_response['items']:
                videos.append({
                    'video_id': item['id']['videoId'],
                    'title': item['snippet']['title'],
                    'description': item['snippet']['description'],
                    'channel_title': item['snippet']['channelTitle'],
                    'published_at': item['snippet']['publishedAt'],
                    'thumbnails': item['snippet']['thumbnails']
                })
            
            logger.info(f"Found {len(videos)} videos")
            return videos
            
        except Exception as e:
            logger.error(f"Error searching videos: {e}")
            return []
    
    def get_trending_videos(self, region_code: str = 'US', category_id: str = '0') -> List[Dict[str, Any]]:
        """
        Get trending videos for analysis.
        
        Args:
            region_code: Region code for trending videos
            category_id: Category ID (0 for all categories)
            
        Returns:
            List of trending videos
        """
        if not self.service:
            logger.error("YouTube service not authenticated")
            return []
        
        try:
            logger.info(f"Fetching trending videos for region: {region_code}")
            
            videos_response = self.service.videos().list(
                part='snippet,statistics',
                chart='mostPopular',
                regionCode=region_code,
                maxResults=50,
                videoCategoryId=category_id if category_id != '0' else None
            ).execute()
            
            trending_videos = []
            for video in videos_response['items']:
                trending_videos.append({
                    'video_id': video['id'],
                    'title': video['snippet']['title'],
                    'channel_title': video['snippet']['channelTitle'],
                    'published_at': video['snippet']['publishedAt'],
                    'view_count': int(video['statistics'].get('viewCount', 0)),
                    'like_count': int(video['statistics'].get('likeCount', 0)),
                    'comment_count': int(video['statistics'].get('commentCount', 0)),
                    'tags': video['snippet'].get('tags', [])
                })
            
            logger.info(f"Fetched {len(trending_videos)} trending videos")
            return trending_videos
            
        except Exception as e:
            logger.error(f"Error fetching trending videos: {e}")
            return []
    
    def update_video_metadata(self, video_id: str, title: Optional[str] = None,
                             description: Optional[str] = None, 
                             tags: Optional[List[str]] = None) -> bool:
        """
        Update video metadata (title, description, tags).
        
        Args:
            video_id: YouTube video ID
            title: New title
            description: New description
            tags: New tags list
            
        Returns:
            True if update successful, False otherwise
        """
        if not self.service:
            logger.error("YouTube service not authenticated")
            return False
        
        try:
            # First get current video data
            video_response = self.service.videos().list(
                part='snippet',
                id=video_id
            ).execute()
            
            if not video_response['items']:
                logger.error(f"Video not found: {video_id}")
                return False
            
            video = video_response['items'][0]
            snippet = video['snippet']
            
            # Update fields if provided
            if title:
                snippet['title'] = title
            if description:
                snippet['description'] = description
            if tags:
                snippet['tags'] = tags
            
            # Update video
            update_response = self.service.videos().update(
                part='snippet',
                body={
                    'id': video_id,
                    'snippet': snippet
                }
            ).execute()
            
            logger.info(f"Successfully updated video metadata: {video_id}")
            return True
            
        except Exception as e:
            logger.error(f"Error updating video metadata: {e}")
            return False
    
    @staticmethod
    def extract_video_id(url: str) -> Optional[str]:
        """
        Extract video ID from YouTube URL.
        
        Args:
            url: YouTube URL
            
        Returns:
            Video ID if found, None otherwise
        """
        import re
        
        patterns = [
            r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)',
            r'youtube\.com\/v\/([^&\n?#]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        return None
    
    def get_video_captions(self, video_id: str) -> Dict[str, Any]:
        """
        Get available captions for a video.
        
        Args:
            video_id: YouTube video ID
            
        Returns:
            Dictionary containing caption information
        """
        if not self.service:
            logger.error("YouTube service not authenticated")
            return {}
        
        try:
            captions_response = self.service.captions().list(
                part='snippet',
                videoId=video_id
            ).execute()
            
            captions_info = {
                'video_id': video_id,
                'captions': []
            }
            
            for caption in captions_response['items']:
                captions_info['captions'].append({
                    'caption_id': caption['id'],
                    'language': caption['snippet']['language'],
                    'name': caption['snippet']['name'],
                    'track_kind': caption['snippet']['trackKind'],
                    'is_auto_synced': caption['snippet']['isAutoSynced']
                })
            
            return captions_info
            
        except Exception as e:
            logger.error(f"Error fetching captions: {e}")
            return {}
    
    def analyze_competitor_videos(self, keywords: List[str], max_videos: int = 20) -> Dict[str, Any]:
        """
        Analyze competitor videos for the given keywords.
        
        Args:
            keywords: List of keywords to search for
            max_videos: Maximum number of videos to analyze per keyword
            
        Returns:
            Analysis of competitor videos
        """
        competitor_analysis = {
            'keywords': keywords,
            'total_videos_analyzed': 0,
            'top_performing_videos': [],
            'common_title_patterns': [],
            'common_tags': [],
            'average_metrics': {}
        }
        
        all_videos = []
        
        for keyword in keywords:
            videos = self.search_videos(keyword, max_videos)
            
            for video in videos:
                # Get detailed metadata
                metadata = self.get_video_metadata(video['video_id'])
                if metadata:
                    all_videos.append(metadata)
        
        competitor_analysis['total_videos_analyzed'] = len(all_videos)
        
        if all_videos:
            # Find top performing videos
            sorted_videos = sorted(all_videos, 
                                 key=lambda x: x['statistics']['view_count'], 
                                 reverse=True)
            competitor_analysis['top_performing_videos'] = sorted_videos[:10]
            
            # Analyze common patterns
            all_titles = [video['title'] for video in all_videos]
            all_tags = []
            for video in all_videos:
                all_tags.extend(video.get('tags', []))
            
            # Common title words
            title_words = []
            for title in all_titles:
                title_words.extend(title.lower().split())
            
            from collections import Counter
            common_words = Counter(title_words).most_common(20)
            competitor_analysis['common_title_patterns'] = [word for word, count in common_words]
            
            # Common tags
            tag_counter = Counter(all_tags)
            competitor_analysis['common_tags'] = [tag for tag, count in tag_counter.most_common(15)]
            
            # Average metrics
            total_views = sum(video['statistics']['view_count'] for video in all_videos)
            total_likes = sum(video['statistics']['like_count'] for video in all_videos)
            total_comments = sum(video['statistics']['comment_count'] for video in all_videos)
            
            competitor_analysis['average_metrics'] = {
                'avg_views': total_views / len(all_videos),
                'avg_likes': total_likes / len(all_videos),
                'avg_comments': total_comments / len(all_videos)
            }
        
        return competitor_analysis