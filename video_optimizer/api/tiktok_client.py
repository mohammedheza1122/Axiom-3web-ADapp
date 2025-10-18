"""
TikTok API Client Module
=======================

Handles TikTok API integration for fetching video metadata and analytics.
Note: TikTok API access is limited and requires approval.
"""

import logging
from typing import Dict, List, Tuple, Any, Optional
import requests
import json
from datetime import datetime, timedelta
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TikTokClient:
    """
    TikTok API client for fetching video data and analytics.
    
    Note: TikTok API access requires approval and has limited functionality.
    This implementation provides a framework for when access is available.
    """
    
    def __init__(self, access_token: Optional[str] = None, client_key: Optional[str] = None):
        """
        Initialize TikTok client.
        
        Args:
            access_token: TikTok API access token
            client_key: TikTok API client key
        """
        self.access_token = access_token or os.getenv('TIKTOK_ACCESS_TOKEN')
        self.client_key = client_key or os.getenv('TIKTOK_CLIENT_KEY')
        self.base_url = 'https://open-api.tiktok.com'
        self.headers = {
            'Authorization': f'Bearer {self.access_token}' if self.access_token else '',
            'Content-Type': 'application/json'
        }
    
    def is_authenticated(self) -> bool:
        """Check if client is properly authenticated."""
        return bool(self.access_token and self.client_key)
    
    def get_user_info(self, user_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Get user information.
        
        Args:
            user_id: TikTok user ID (if None, gets authenticated user's info)
            
        Returns:
            Dictionary containing user information
        """
        if not self.is_authenticated():
            logger.error("TikTok client not authenticated")
            return {}
        
        try:
            endpoint = '/v2/user/info/'
            url = f"{self.base_url}{endpoint}"
            
            params = {
                'fields': 'open_id,union_id,avatar_url,display_name,bio_description,profile_deep_link,is_verified,follower_count,following_count,likes_count,video_count'
            }
            
            if user_id:
                params['open_id'] = user_id
            
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get('error', {}).get('code') == 'ok':
                user_info = data.get('data', {}).get('user', {})
                
                return {
                    'user_id': user_info.get('open_id'),
                    'display_name': user_info.get('display_name'),
                    'bio': user_info.get('bio_description'),
                    'avatar_url': user_info.get('avatar_url'),
                    'is_verified': user_info.get('is_verified', False),
                    'follower_count': user_info.get('follower_count', 0),
                    'following_count': user_info.get('following_count', 0),
                    'likes_count': user_info.get('likes_count', 0),
                    'video_count': user_info.get('video_count', 0),
                    'profile_url': user_info.get('profile_deep_link')
                }
            else:
                logger.error(f"TikTok API error: {data.get('error', {})}")
                return {}
                
        except Exception as e:
            logger.error(f"Error fetching TikTok user info: {e}")
            return {}
    
    def get_user_videos(self, user_id: Optional[str] = None, max_count: int = 20) -> List[Dict[str, Any]]:
        """
        Get user's videos.
        
        Args:
            user_id: TikTok user ID (if None, gets authenticated user's videos)
            max_count: Maximum number of videos to fetch
            
        Returns:
            List of video dictionaries
        """
        if not self.is_authenticated():
            logger.error("TikTok client not authenticated")
            return []
        
        try:
            endpoint = '/v2/video/list/'
            url = f"{self.base_url}{endpoint}"
            
            params = {
                'fields': 'id,title,video_description,duration,cover_image_url,embed_html,embed_link,like_count,comment_count,share_count,view_count',
                'max_count': min(max_count, 20)  # TikTok API limit
            }
            
            if user_id:
                params['open_id'] = user_id
            
            response = requests.post(url, headers=self.headers, json=params)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get('error', {}).get('code') == 'ok':
                videos_data = data.get('data', {}).get('videos', [])
                
                videos = []
                for video in videos_data:
                    videos.append({
                        'video_id': video.get('id'),
                        'title': video.get('title', ''),
                        'description': video.get('video_description', ''),
                        'duration': video.get('duration', 0),
                        'cover_image_url': video.get('cover_image_url'),
                        'embed_html': video.get('embed_html'),
                        'embed_link': video.get('embed_link'),
                        'statistics': {
                            'like_count': video.get('like_count', 0),
                            'comment_count': video.get('comment_count', 0),
                            'share_count': video.get('share_count', 0),
                            'view_count': video.get('view_count', 0)
                        }
                    })
                
                return videos
            else:
                logger.error(f"TikTok API error: {data.get('error', {})}")
                return []
                
        except Exception as e:
            logger.error(f"Error fetching TikTok videos: {e}")
            return []
    
    def get_video_comments(self, video_id: str, max_count: int = 50) -> List[Dict[str, Any]]:
        """
        Get comments for a video.
        
        Args:
            video_id: TikTok video ID
            max_count: Maximum number of comments to fetch
            
        Returns:
            List of comment dictionaries
        """
        if not self.is_authenticated():
            logger.error("TikTok client not authenticated")
            return []
        
        try:
            endpoint = '/v2/video/comment/list/'
            url = f"{self.base_url}{endpoint}"
            
            params = {
                'video_id': video_id,
                'fields': 'id,text,like_count,reply_count,create_time',
                'max_count': min(max_count, 50)
            }
            
            response = requests.post(url, headers=self.headers, json=params)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get('error', {}).get('code') == 'ok':
                comments_data = data.get('data', {}).get('comments', [])
                
                comments = []
                for comment in comments_data:
                    comments.append({
                        'comment_id': comment.get('id'),
                        'text': comment.get('text'),
                        'like_count': comment.get('like_count', 0),
                        'reply_count': comment.get('reply_count', 0),
                        'create_time': comment.get('create_time')
                    })
                
                return comments
            else:
                logger.error(f"TikTok API error: {data.get('error', {})}")
                return []
                
        except Exception as e:
            logger.error(f"Error fetching TikTok comments: {e}")
            return []
    
    def analyze_trending_hashtags(self) -> List[Dict[str, Any]]:
        """
        Analyze trending hashtags (simulated - requires special API access).
        
        Returns:
            List of trending hashtag information
        """
        # Note: This would require special API access that's not generally available
        logger.warning("Trending hashtags analysis requires special TikTok API access")
        
        # Return some common trending hashtag categories as placeholders
        return [
            {'hashtag': '#fyp', 'category': 'discovery', 'estimated_reach': 'very_high'},
            {'hashtag': '#foryou', 'category': 'discovery', 'estimated_reach': 'very_high'},
            {'hashtag': '#viral', 'category': 'discovery', 'estimated_reach': 'high'},
            {'hashtag': '#trending', 'category': 'discovery', 'estimated_reach': 'high'},
            {'hashtag': '#comedy', 'category': 'entertainment', 'estimated_reach': 'medium'},
            {'hashtag': '#funny', 'category': 'entertainment', 'estimated_reach': 'medium'},
            {'hashtag': '#dance', 'category': 'entertainment', 'estimated_reach': 'medium'},
            {'hashtag': '#music', 'category': 'entertainment', 'estimated_reach': 'medium'},
            {'hashtag': '#lifestyle', 'category': 'lifestyle', 'estimated_reach': 'medium'},
            {'hashtag': '#motivation', 'category': 'lifestyle', 'estimated_reach': 'low'}
        ]
    
    def get_optimal_posting_times(self, user_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Get optimal posting times based on audience (simulated).
        
        Args:
            user_id: TikTok user ID
            
        Returns:
            Dictionary with optimal posting time recommendations
        """
        # This would require analytics API access which is very limited
        logger.info("Providing general optimal posting time recommendations")
        
        return {
            'timezone': 'UTC',
            'optimal_times': [
                {'day': 'Monday', 'times': ['18:00', '19:00', '20:00']},
                {'day': 'Tuesday', 'times': ['18:00', '19:00', '20:00']},
                {'day': 'Wednesday', 'times': ['18:00', '19:00', '20:00']},
                {'day': 'Thursday', 'times': ['18:00', '19:00', '20:00']},
                {'day': 'Friday', 'times': ['17:00', '18:00', '19:00', '20:00']},
                {'day': 'Saturday', 'times': ['11:00', '12:00', '19:00', '20:00']},
                {'day': 'Sunday', 'times': ['11:00', '12:00', '19:00', '20:00']}
            ],
            'peak_days': ['Friday', 'Saturday', 'Sunday'],
            'audience_activity': {
                'most_active_hours': ['18:00-21:00'],
                'least_active_hours': ['02:00-08:00']
            },
            'recommendations': [
                'Post during evening hours (6-9 PM) for maximum engagement',
                'Weekend posts tend to perform better',
                'Avoid early morning hours (2-8 AM)',
                'Consider your target audience timezone'
            ]
        }
    
    def generate_tiktok_optimization_tips(self, video_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate TikTok-specific optimization tips based on video analysis.
        
        Args:
            video_analysis: Video analysis results
            
        Returns:
            TikTok optimization recommendations
        """
        duration = video_analysis.get('metadata', {}).get('duration', 0)
        transcript = video_analysis.get('transcript', {})
        
        tips = {
            'duration_optimization': self._get_duration_tips(duration),
            'content_optimization': self._get_content_tips(transcript),
            'hashtag_strategy': self._get_hashtag_strategy(transcript),
            'engagement_tactics': self._get_engagement_tactics(),
            'trending_elements': self._get_trending_elements()
        }
        
        return tips
    
    def _get_duration_tips(self, duration: float) -> Dict[str, Any]:
        """Get duration-specific tips for TikTok."""
        if duration <= 15:
            return {
                'status': 'optimal',
                'message': 'Perfect duration for TikTok - short and engaging',
                'tips': [
                    'Hook viewers in the first 3 seconds',
                    'Keep content fast-paced',
                    'End with a strong call-to-action'
                ]
            }
        elif duration <= 30:
            return {
                'status': 'good',
                'message': 'Good duration - allows for more content development',
                'tips': [
                    'Maintain high energy throughout',
                    'Use quick cuts and transitions',
                    'Include multiple engaging moments'
                ]
            }
        elif duration <= 60:
            return {
                'status': 'acceptable',
                'message': 'Longer content - ensure every second counts',
                'tips': [
                    'Front-load the most engaging content',
                    'Use text overlays to maintain attention',
                    'Consider breaking into multiple shorter videos'
                ]
            }
        else:
            return {
                'status': 'too_long',
                'message': 'Consider shortening for better TikTok performance',
                'tips': [
                    'Extract the best 15-30 second segments',
                    'Create a series of shorter videos',
                    'Focus on the most viral moments'
                ]
            }
    
    def _get_content_tips(self, transcript: Dict[str, Any]) -> List[str]:
        """Get content optimization tips."""
        tips = [
            'Start with a hook in the first 3 seconds',
            'Use trending sounds or create original audio',
            'Include visual effects and transitions',
            'Add text overlays for key points',
            'Use close-up shots for better mobile viewing',
            'Include a clear call-to-action',
            'Engage with trends and challenges',
            'Show your personality and be authentic'
        ]
        
        # Add specific tips based on content
        full_text = transcript.get('full_text', '').lower()
        
        if 'question' in full_text or '?' in full_text:
            tips.append('Questions drive engagement - encourage responses')
        
        if any(word in full_text for word in ['tutorial', 'how to', 'learn']):
            tips.append('Educational content performs well - make it visually engaging')
        
        if any(word in full_text for word in ['funny', 'comedy', 'joke']):
            tips.append('Comedy content: timing is everything, use quick cuts')
        
        return tips
    
    def _get_hashtag_strategy(self, transcript: Dict[str, Any]) -> Dict[str, Any]:
        """Get hashtag strategy recommendations."""
        return {
            'recommended_count': '3-5 hashtags',
            'strategy': [
                'Use 1-2 trending hashtags (#fyp, #foryou)',
                'Include 1-2 niche hashtags relevant to your content',
                'Add 1-2 branded or unique hashtags',
                'Avoid overusing hashtags (reduces reach)',
                'Research trending hashtags in your niche'
            ],
            'trending_hashtags': [
                '#fyp', '#foryou', '#viral', '#trending', '#tiktok'
            ],
            'content_specific': self._suggest_content_hashtags(transcript)
        }
    
    def _suggest_content_hashtags(self, transcript: Dict[str, Any]) -> List[str]:
        """Suggest hashtags based on content."""
        hashtags = []
        full_text = transcript.get('full_text', '').lower()
        
        # Content type hashtags
        if any(word in full_text for word in ['funny', 'comedy', 'joke', 'laugh']):
            hashtags.extend(['#comedy', '#funny', '#humor'])
        
        if any(word in full_text for word in ['tutorial', 'how to', 'learn', 'tip']):
            hashtags.extend(['#tutorial', '#howto', '#tips', '#educational'])
        
        if any(word in full_text for word in ['dance', 'dancing', 'choreography']):
            hashtags.extend(['#dance', '#dancing', '#choreography'])
        
        if any(word in full_text for word in ['food', 'cooking', 'recipe']):
            hashtags.extend(['#food', '#cooking', '#recipe', '#foodtok'])
        
        if any(word in full_text for word in ['fitness', 'workout', 'exercise']):
            hashtags.extend(['#fitness', '#workout', '#fitnessmotivation'])
        
        if any(word in full_text for word in ['travel', 'vacation', 'adventure']):
            hashtags.extend(['#travel', '#vacation', '#adventure', '#traveltok'])
        
        return hashtags[:5]  # Limit to 5 suggestions
    
    def _get_engagement_tactics(self) -> List[str]:
        """Get engagement tactics for TikTok."""
        return [
            'Ask questions to encourage comments',
            'Use duets and stitches with popular content',
            'Respond to comments with video replies',
            'Create content that invites participation',
            'Use trending sounds and effects',
            'Post consistently (1-3 times per day)',
            'Engage with your audience quickly after posting',
            'Collaborate with other creators',
            'Jump on trending challenges early',
            'Create series or multi-part content'
        ]
    
    def _get_trending_elements(self) -> Dict[str, List[str]]:
        """Get current trending elements for TikTok."""
        return {
            'visual_effects': [
                'Green screen effects',
                'Time warp scan',
                'Beauty filters',
                'AR effects',
                'Transition effects'
            ],
            'content_formats': [
                'Before and after reveals',
                'Day in my life (GRWM)',
                'Reaction videos',
                'Tutorials and tips',
                'Storytimes',
                'Challenges and trends'
            ],
            'engagement_hooks': [
                'POV (Point of View) content',
                'This or that questions',
                'Unpopular opinion posts',
                'Plot twist reveals',
                'Cliffhanger endings'
            ]
        }
    
    @staticmethod
    def extract_tiktok_username(url: str) -> Optional[str]:
        """
        Extract username from TikTok URL.
        
        Args:
            url: TikTok URL
            
        Returns:
            Username if found, None otherwise
        """
        import re
        
        patterns = [
            r'tiktok\.com/@([^/?]+)',
            r'tiktok\.com/([^/@?]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        return None
    
    @staticmethod
    def extract_video_id(url: str) -> Optional[str]:
        """
        Extract video ID from TikTok URL.
        
        Args:
            url: TikTok URL
            
        Returns:
            Video ID if found, None otherwise
        """
        import re
        
        patterns = [
            r'tiktok\.com/.*/video/(\d+)',
            r'vm\.tiktok\.com/([A-Za-z0-9]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        return None