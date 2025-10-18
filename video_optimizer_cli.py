#!/usr/bin/env python3
"""
Video Content Growth and Optimization CLI
========================================

Main command-line interface for the video optimization system.
Provides easy access to all video analysis and optimization features.
"""

import argparse
import json
import logging
import os
import sys
from pathlib import Path
from typing import Dict, Any, Optional
import traceback

# Add the video_optimizer package to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from video_optimizer.core.video_processor import VideoProcessor
from video_optimizer.analysis.sentiment_analyzer import SentimentAnalyzer
from video_optimizer.analysis.highlights_extractor import HighlightsExtractor
from video_optimizer.core.content_optimizer import ContentOptimizer
from video_optimizer.api.youtube_client import YouTubeClient
from video_optimizer.api.tiktok_client import TikTokClient
from video_optimizer.utils.ab_test_optimizer import ABTestOptimizer

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class VideoOptimizerCLI:
    """
    Main CLI class for video content optimization.
    """
    
    def __init__(self):
        """Initialize the CLI with all necessary components."""
        self.video_processor = VideoProcessor()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.highlights_extractor = HighlightsExtractor()
        self.content_optimizer = ContentOptimizer()
        self.ab_test_optimizer = ABTestOptimizer()
        self.youtube_client = None
        self.tiktok_client = None
    
    def process_video_file(self, video_path: str, output_file: Optional[str] = None) -> Dict[str, Any]:
        """
        Process a local video file and generate optimization recommendations.
        
        Args:
            video_path: Path to the video file
            output_file: Optional path to save results JSON
            
        Returns:
            Complete analysis and optimization results
        """
        logger.info(f"Starting video optimization for: {video_path}")
        
        try:
            # Step 1: Process video (transcription, audio/visual analysis)
            logger.info("Step 1: Processing video file...")
            video_analysis = self.video_processor.process_video(video_path)
            
            # Step 2: Sentiment and emotional analysis
            logger.info("Step 2: Analyzing sentiment and emotions...")
            sentiment_analysis = self.sentiment_analyzer.analyze_transcript(
                video_analysis['transcript'],
                video_analysis['audio_features']
            )
            
            # Step 3: Extract highlights
            logger.info("Step 3: Extracting viral highlights...")
            highlights = self.highlights_extractor.extract_highlights(
                video_analysis, sentiment_analysis, num_highlights=5
            )
            
            # Step 4: Optimize content
            logger.info("Step 4: Optimizing content...")
            optimization_results = self.content_optimizer.optimize_content(
                video_analysis, sentiment_analysis, highlights
            )
            
            # Step 5: Generate A/B test recommendations
            logger.info("Step 5: Generating A/B test recommendations...")
            ab_test_plan = self.ab_test_optimizer.create_ab_test_plan(
                optimization_results, test_type='title_thumbnail'
            )
            
            # Compile final results
            final_results = {
                'transcript': video_analysis['transcript']['full_text'],
                'sentiment_summary': sentiment_analysis.get('sentiment_summary', ''),
                'highlights': highlights,
                'titles': optimization_results['titles'],
                'description': optimization_results['description'],
                'tags': optimization_results['tags'],
                'thumbnails': optimization_results['thumbnails'],
                'ab_test': ab_test_plan,
                'processing_metadata': {
                    'video_path': video_path,
                    'duration': video_analysis['metadata'].get('duration', 0),
                    'processing_time': 'completed',
                    'viral_moments_count': len(sentiment_analysis.get('viral_moments', [])),
                    'highlights_count': len(highlights)
                }
            }
            
            # Save results if output file specified
            if output_file:
                self._save_results(final_results, output_file)
                logger.info(f"Results saved to: {output_file}")
            
            logger.info("Video optimization completed successfully!")
            return final_results
            
        except Exception as e:
            logger.error(f"Error processing video: {e}")
            logger.error(traceback.format_exc())
            raise
    
    def process_youtube_video(self, video_url: str, credentials_file: Optional[str] = None,
                             output_file: Optional[str] = None) -> Dict[str, Any]:
        """
        Process a YouTube video using the API.
        
        Args:
            video_url: YouTube video URL
            credentials_file: Path to YouTube API credentials
            output_file: Optional path to save results JSON
            
        Returns:
            Complete analysis and optimization results
        """
        logger.info(f"Processing YouTube video: {video_url}")
        
        try:
            # Initialize YouTube client
            self.youtube_client = YouTubeClient(credentials_file)
            if not self.youtube_client.authenticate():
                raise Exception("Failed to authenticate with YouTube API")
            
            # Extract video ID
            video_id = YouTubeClient.extract_video_id(video_url)
            if not video_id:
                raise ValueError(f"Could not extract video ID from URL: {video_url}")
            
            # Get video metadata
            logger.info("Fetching YouTube video metadata...")
            metadata = self.youtube_client.get_video_metadata(video_id)
            
            if not metadata:
                raise Exception(f"Could not fetch metadata for video: {video_id}")
            
            # Get analytics if available
            analytics = self.youtube_client.get_video_analytics(video_id)
            
            # For YouTube videos, we work with existing metadata
            # In a full implementation, you'd download the video for processing
            # For now, we'll simulate analysis based on metadata
            
            results = self._analyze_youtube_metadata(metadata, analytics)
            
            # Save results if output file specified
            if output_file:
                self._save_results(results, output_file)
                logger.info(f"Results saved to: {output_file}")
            
            logger.info("YouTube video analysis completed!")
            return results
            
        except Exception as e:
            logger.error(f"Error processing YouTube video: {e}")
            logger.error(traceback.format_exc())
            raise
    
    def analyze_competitor_content(self, keywords: list, platform: str = 'youtube',
                                  output_file: Optional[str] = None) -> Dict[str, Any]:
        """
        Analyze competitor content for given keywords.
        
        Args:
            keywords: List of keywords to analyze
            platform: Platform to analyze ('youtube' or 'tiktok')
            output_file: Optional path to save results JSON
            
        Returns:
            Competitor analysis results
        """
        logger.info(f"Analyzing competitor content for keywords: {keywords}")
        
        try:
            if platform.lower() == 'youtube':
                if not self.youtube_client:
                    self.youtube_client = YouTubeClient()
                    if not self.youtube_client.authenticate():
                        raise Exception("Failed to authenticate with YouTube API")
                
                analysis = self.youtube_client.analyze_competitor_videos(keywords)
                
            elif platform.lower() == 'tiktok':
                if not self.tiktok_client:
                    self.tiktok_client = TikTokClient()
                
                # TikTok analysis would be implemented here
                # For now, return placeholder
                analysis = {
                    'platform': 'tiktok',
                    'keywords': keywords,
                    'message': 'TikTok competitor analysis requires API access approval'
                }
            else:
                raise ValueError(f"Unsupported platform: {platform}")
            
            # Generate optimization insights based on competitor analysis
            insights = self._generate_competitor_insights(analysis)
            
            results = {
                'competitor_analysis': analysis,
                'optimization_insights': insights,
                'recommendations': self._generate_competitive_recommendations(analysis)
            }
            
            # Save results if output file specified
            if output_file:
                self._save_results(results, output_file)
                logger.info(f"Competitor analysis saved to: {output_file}")
            
            return results
            
        except Exception as e:
            logger.error(f"Error analyzing competitor content: {e}")
            logger.error(traceback.format_exc())
            raise
    
    def create_ab_test_plan(self, optimization_results_file: str, test_type: str = 'title_thumbnail',
                           output_file: Optional[str] = None) -> Dict[str, Any]:
        """
        Create A/B test plan from optimization results.
        
        Args:
            optimization_results_file: Path to optimization results JSON
            test_type: Type of A/B test to create
            output_file: Optional path to save test plan
            
        Returns:
            A/B test plan
        """
        logger.info(f"Creating A/B test plan from: {optimization_results_file}")
        
        try:
            # Load optimization results
            with open(optimization_results_file, 'r') as f:
                optimization_results = json.load(f)
            
            # Create A/B test plan
            test_plan = self.ab_test_optimizer.create_ab_test_plan(
                optimization_results, test_type
            )
            
            # Save test plan if output file specified
            if output_file:
                self._save_results(test_plan, output_file)
                logger.info(f"A/B test plan saved to: {output_file}")
            
            return test_plan
            
        except Exception as e:
            logger.error(f"Error creating A/B test plan: {e}")
            logger.error(traceback.format_exc())
            raise
    
    def _analyze_youtube_metadata(self, metadata: Dict[str, Any], 
                                 analytics: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze YouTube video based on metadata (simplified version)."""
        # This is a simplified analysis based on metadata only
        # In a full implementation, you'd process the actual video content
        
        title = metadata.get('title', '')
        description = metadata.get('description', '')
        tags = metadata.get('tags', [])
        
        # Simulate transcript from title and description
        simulated_transcript = {
            'full_text': f"{title}. {description}",
            'segments': [
                {
                    'start': 0,
                    'end': 30,
                    'text': title
                }
            ]
        }
        
        # Simulate audio features
        simulated_audio = {
            'rms_energy': {'values': [0.1] * 100, 'mean': 0.1, 'std': 0.02},
            'frame_times': list(range(100))
        }
        
        # Run sentiment analysis on available text
        sentiment_analysis = self.sentiment_analyzer.analyze_transcript(
            simulated_transcript, simulated_audio
        )
        
        # Generate optimization recommendations
        optimization_results = self.content_optimizer.optimize_content(
            {'transcript': simulated_transcript, 'metadata': metadata},
            sentiment_analysis,
            []  # No highlights for metadata-only analysis
        )
        
        return {
            'video_metadata': metadata,
            'analytics': analytics,
            'current_performance': {
                'title': title,
                'description': description,
                'tags': tags,
                'view_count': metadata.get('statistics', {}).get('view_count', 0),
                'like_count': metadata.get('statistics', {}).get('like_count', 0)
            },
            'optimization_recommendations': optimization_results,
            'sentiment_analysis': sentiment_analysis.get('sentiment_summary', ''),
            'note': 'Analysis based on metadata only. For full analysis, process video file directly.'
        }
    
    def _generate_competitor_insights(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Generate insights from competitor analysis."""
        insights = {
            'title_patterns': [],
            'tag_opportunities': [],
            'content_gaps': [],
            'performance_benchmarks': {}
        }
        
        if 'common_title_patterns' in analysis:
            insights['title_patterns'] = analysis['common_title_patterns'][:10]
        
        if 'common_tags' in analysis:
            insights['tag_opportunities'] = analysis['common_tags'][:15]
        
        if 'average_metrics' in analysis:
            insights['performance_benchmarks'] = analysis['average_metrics']
        
        return insights
    
    def _generate_competitive_recommendations(self, analysis: Dict[str, Any]) -> list:
        """Generate recommendations based on competitor analysis."""
        recommendations = [
            "Analyze top-performing competitor titles for pattern insights",
            "Consider incorporating successful tag strategies from competitors",
            "Identify content gaps in competitor coverage for opportunity areas",
            "Benchmark your performance against competitor averages"
        ]
        
        # Add specific recommendations based on analysis
        if 'top_performing_videos' in analysis and analysis['top_performing_videos']:
            top_video = analysis['top_performing_videos'][0]
            recommendations.append(
                f"Study the top performer: '{top_video.get('title', 'N/A')}' "
                f"with {top_video.get('statistics', {}).get('view_count', 0):,} views"
            )
        
        return recommendations
    
    def _save_results(self, results: Dict[str, Any], output_file: str):
        """Save results to JSON file."""
        try:
            # Ensure output directory exists
            output_path = Path(output_file)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Save with pretty formatting
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
                
        except Exception as e:
            logger.error(f"Error saving results to {output_file}: {e}")
            raise
    
    def print_summary(self, results: Dict[str, Any]):
        """Print a summary of optimization results to console."""
        print("\n" + "="*80)
        print("VIDEO OPTIMIZATION SUMMARY")
        print("="*80)
        
        # Basic info
        if 'processing_metadata' in results:
            metadata = results['processing_metadata']
            print(f"Video: {metadata.get('video_path', 'N/A')}")
            print(f"Duration: {metadata.get('duration', 0):.1f} seconds")
            print(f"Viral Moments Found: {metadata.get('viral_moments_count', 0)}")
            print(f"Highlights Extracted: {metadata.get('highlights_count', 0)}")
        
        print("\n" + "-"*40)
        print("SENTIMENT SUMMARY")
        print("-"*40)
        print(results.get('sentiment_summary', 'No sentiment analysis available'))
        
        # Top titles
        if 'titles' in results and results['titles']:
            print("\n" + "-"*40)
            print("TOP OPTIMIZED TITLES")
            print("-"*40)
            for i, title in enumerate(results['titles'][:3], 1):
                print(f"{i}. {title['text']}")
                print(f"   Click Probability: {title['click_probability']:.2f}")
        
        # Highlights
        if 'highlights' in results and results['highlights']:
            print("\n" + "-"*40)
            print("VIRAL HIGHLIGHTS")
            print("-"*40)
            for i, highlight in enumerate(results['highlights'][:3], 1):
                print(f"{i}. {highlight['start']} - {highlight['end']}")
                print(f"   {highlight['caption']}")
                print(f"   Virality Score: {highlight['virality_score']:.2f}")
        
        # A/B Test
        if 'ab_test' in results and 'title_a' in results['ab_test']:
            ab_test = results['ab_test']
            print("\n" + "-"*40)
            print("A/B TEST RECOMMENDATION")
            print("-"*40)
            print(f"Title A: {ab_test['title_a']}")
            print(f"Title B: {ab_test['title_b']}")
            print(f"Expected CTR Gain: {ab_test['expected_ctr_gain']}")
        
        print("\n" + "="*80)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Video Content Growth and Optimization System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Process local video file
  python video_optimizer_cli.py process-file video.mp4 --output results.json
  
  # Process YouTube video
  python video_optimizer_cli.py process-youtube "https://youtube.com/watch?v=..." --output results.json
  
  # Analyze competitors
  python video_optimizer_cli.py analyze-competitors "tech reviews" "gadget unboxing" --platform youtube
  
  # Create A/B test plan
  python video_optimizer_cli.py create-ab-test results.json --test-type title_thumbnail
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Process video file command
    process_file_parser = subparsers.add_parser('process-file', help='Process local video file')
    process_file_parser.add_argument('video_path', help='Path to video file')
    process_file_parser.add_argument('--output', '-o', help='Output JSON file path')
    process_file_parser.add_argument('--whisper-model', default='base', 
                                   choices=['tiny', 'base', 'small', 'medium', 'large'],
                                   help='Whisper model size for transcription')
    process_file_parser.add_argument('--no-summary', action='store_true', 
                                   help='Skip printing summary to console')
    
    # Process YouTube video command
    process_youtube_parser = subparsers.add_parser('process-youtube', help='Process YouTube video')
    process_youtube_parser.add_argument('video_url', help='YouTube video URL')
    process_youtube_parser.add_argument('--output', '-o', help='Output JSON file path')
    process_youtube_parser.add_argument('--credentials', help='YouTube API credentials file')
    process_youtube_parser.add_argument('--no-summary', action='store_true',
                                      help='Skip printing summary to console')
    
    # Analyze competitors command
    analyze_parser = subparsers.add_parser('analyze-competitors', help='Analyze competitor content')
    analyze_parser.add_argument('keywords', nargs='+', help='Keywords to analyze')
    analyze_parser.add_argument('--platform', choices=['youtube', 'tiktok'], default='youtube',
                               help='Platform to analyze')
    analyze_parser.add_argument('--output', '-o', help='Output JSON file path')
    analyze_parser.add_argument('--credentials', help='API credentials file')
    
    # Create A/B test command
    ab_test_parser = subparsers.add_parser('create-ab-test', help='Create A/B test plan')
    ab_test_parser.add_argument('results_file', help='Optimization results JSON file')
    ab_test_parser.add_argument('--test-type', choices=['title', 'thumbnail', 'title_thumbnail', 'description'],
                               default='title_thumbnail', help='Type of A/B test')
    ab_test_parser.add_argument('--output', '-o', help='Output JSON file path')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # Initialize CLI
    cli = VideoOptimizerCLI()
    
    try:
        if args.command == 'process-file':
            # Set Whisper model
            cli.video_processor.whisper_model = args.whisper_model
            cli.video_processor._load_whisper_model()
            
            # Process video file
            results = cli.process_video_file(args.video_path, args.output)
            
            if not args.no_summary:
                cli.print_summary(results)
        
        elif args.command == 'process-youtube':
            # Process YouTube video
            results = cli.process_youtube_video(args.video_url, args.credentials, args.output)
            
            if not args.no_summary:
                cli.print_summary(results)
        
        elif args.command == 'analyze-competitors':
            # Analyze competitor content
            results = cli.analyze_competitor_content(args.keywords, args.platform, args.output)
            
            print("\nCompetitor Analysis Results:")
            print(json.dumps(results, indent=2))
        
        elif args.command == 'create-ab-test':
            # Create A/B test plan
            test_plan = cli.create_ab_test_plan(args.results_file, args.test_type, args.output)
            
            print("\nA/B Test Plan:")
            print(json.dumps(test_plan, indent=2))
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Command failed: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()