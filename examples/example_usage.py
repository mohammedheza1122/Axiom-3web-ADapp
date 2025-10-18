#!/usr/bin/env python3
"""
Video Optimizer Usage Examples
=============================

This file demonstrates various ways to use the video optimization system
for different use cases and workflows.
"""

import sys
import os
import json
from pathlib import Path

# Add the parent directory to the path to import video_optimizer
sys.path.insert(0, str(Path(__file__).parent.parent))

from video_optimizer.core.video_processor import VideoProcessor
from video_optimizer.analysis.sentiment_analyzer import SentimentAnalyzer
from video_optimizer.analysis.highlights_extractor import HighlightsExtractor
from video_optimizer.core.content_optimizer import ContentOptimizer
from video_optimizer.api.youtube_client import YouTubeClient
from video_optimizer.utils.ab_test_optimizer import ABTestOptimizer


def example_1_basic_video_processing():
    """
    Example 1: Basic video processing and optimization
    """
    print("Example 1: Basic Video Processing")
    print("=" * 50)
    
    # Initialize components
    processor = VideoProcessor(whisper_model="base")
    sentiment_analyzer = SentimentAnalyzer(use_transformers=False)  # Faster processing
    highlights_extractor = HighlightsExtractor()
    content_optimizer = ContentOptimizer()
    
    # Process video (replace with your video path)
    video_path = "sample_video.mp4"
    
    if not os.path.exists(video_path):
        print(f"Video file not found: {video_path}")
        print("Please provide a valid video file path")
        return
    
    try:
        # Step 1: Process video
        print("Processing video...")
        video_analysis = processor.process_video(video_path)
        print(f"✓ Video processed: {video_analysis['metadata']['duration']:.1f} seconds")
        
        # Step 2: Analyze sentiment
        print("Analyzing sentiment...")
        sentiment_analysis = sentiment_analyzer.analyze_transcript(
            video_analysis['transcript'],
            video_analysis['audio_features']
        )
        print(f"✓ Found {len(sentiment_analysis.get('viral_moments', []))} viral moments")
        
        # Step 3: Extract highlights
        print("Extracting highlights...")
        highlights = highlights_extractor.extract_highlights(
            video_analysis, sentiment_analysis, num_highlights=3
        )
        print(f"✓ Extracted {len(highlights)} highlights")
        
        # Step 4: Optimize content
        print("Optimizing content...")
        optimization = content_optimizer.optimize_content(
            video_analysis, sentiment_analysis, highlights
        )
        print(f"✓ Generated {len(optimization['titles'])} title options")
        
        # Display results
        print("\nTop 3 Optimized Titles:")
        for i, title in enumerate(optimization['titles'][:3], 1):
            print(f"{i}. {title['text']} (Score: {title['click_probability']:.2f})")
        
        print(f"\nSentiment Summary:")
        print(sentiment_analysis.get('sentiment_summary', 'No summary available'))
        
        if highlights:
            print(f"\nTop Highlight:")
            highlight = highlights[0]
            print(f"Time: {highlight['start']} - {highlight['end']}")
            print(f"Caption: {highlight['caption']}")
            print(f"Virality Score: {highlight['virality_score']:.2f}")
        
    except Exception as e:
        print(f"Error processing video: {e}")


def example_2_youtube_integration():
    """
    Example 2: YouTube API integration for existing video analysis
    """
    print("\nExample 2: YouTube Integration")
    print("=" * 50)
    
    # Initialize YouTube client
    youtube_client = YouTubeClient()
    
    # Note: This requires YouTube API credentials
    try:
        if youtube_client.authenticate():
            print("✓ YouTube API authenticated")
            
            # Example video ID (replace with actual video)
            video_id = "dQw4w9WgXcQ"  # Rick Roll as example
            
            # Get video metadata
            metadata = youtube_client.get_video_metadata(video_id)
            
            if metadata:
                print(f"Video Title: {metadata['title']}")
                print(f"Views: {metadata['statistics']['view_count']:,}")
                print(f"Likes: {metadata['statistics']['like_count']:,}")
                print(f"Duration: {metadata['duration']}")
                
                # Get analytics (if available)
                analytics = youtube_client.get_video_analytics(video_id)
                if analytics.get('metrics'):
                    print("Analytics available:", list(analytics['metrics'].keys()))
                
                # Analyze competitor videos
                print("\nAnalyzing competitor content...")
                competitor_analysis = youtube_client.analyze_competitor_videos(
                    ["music video", "pop music"], max_videos=10
                )
                
                if competitor_analysis['total_videos_analyzed'] > 0:
                    print(f"Analyzed {competitor_analysis['total_videos_analyzed']} competitor videos")
                    print("Common title patterns:", competitor_analysis['common_title_patterns'][:5])
                    print("Common tags:", competitor_analysis['common_tags'][:5])
            
        else:
            print("YouTube API authentication failed")
            print("Make sure you have valid credentials file")
            
    except Exception as e:
        print(f"YouTube integration error: {e}")


def example_3_ab_testing_workflow():
    """
    Example 3: Complete A/B testing workflow
    """
    print("\nExample 3: A/B Testing Workflow")
    print("=" * 50)
    
    # Sample optimization results (normally from video processing)
    sample_optimization_results = {
        'titles': [
            {'text': 'This AMAZING Discovery Will Change Everything!', 'click_probability': 0.87},
            {'text': 'Scientists Discover Something Incredible', 'click_probability': 0.72},
            {'text': 'You Won\'t Believe What They Found!', 'click_probability': 0.85},
            {'text': 'The Truth About This Discovery', 'click_probability': 0.68}
        ],
        'thumbnails': [
            {
                'concept': 'Excited/surprised face with bright colors',
                'overlay_text': 'AMAZING!',
                'style': 'Bright, energetic colors (yellow, orange, red)'
            },
            {
                'concept': 'Bold text overlay with minimal background',
                'overlay_text': 'DISCOVERY',
                'style': 'High contrast (white text on dark background)'
            }
        ],
        'description': 'Amazing discovery that will blow your mind...',
        'tags': ['discovery', 'science', 'amazing', 'viral']
    }
    
    # Initialize A/B test optimizer
    ab_optimizer = ABTestOptimizer()
    
    # Create different types of A/B tests
    
    # 1. Title A/B test
    print("Creating title A/B test...")
    title_test = ab_optimizer.create_ab_test_plan(
        sample_optimization_results, test_type='title'
    )
    
    print(f"Test ID: {title_test['test_id']}")
    print(f"Variant A: {title_test['variants']['variant_a']['title']}")
    print(f"Variant B: {title_test['variants']['variant_b']['title']}")
    print(f"Minimum sample size: {title_test['test_setup']['minimum_sample_size']}")
    print(f"Recommended duration: {title_test['test_setup']['recommended_duration_days']} days")
    
    # 2. Combined title + thumbnail test
    print("\nCreating combined title + thumbnail test...")
    combined_test = ab_optimizer.create_ab_test_plan(
        sample_optimization_results, test_type='title_thumbnail'
    )
    
    print(f"Test Matrix:")
    for variant_name, variant_data in combined_test['test_matrix'].items():
        print(f"  {variant_name}: {variant_data['title'][:50]}... + {variant_data['thumbnail']}")
    
    # 3. Simulate test results analysis
    print("\nSimulating test results analysis...")
    
    # Sample test results data
    test_results = {
        'test_id': title_test['test_id'],
        'test_type': 'title_ab_test',
        'results': {
            'variant_a': {
                'impressions': 1000,
                'clicks': 50,
                'watch_time': 2500,
                'subscribers': 12
            },
            'variant_b': {
                'impressions': 1000,
                'clicks': 67,
                'watch_time': 2800,
                'subscribers': 18
            }
        }
    }
    
    # Analyze results
    analysis = ab_optimizer.analyze_test_results(test_results)
    
    print(f"Test Analysis Results:")
    print(f"Winner: {analysis['winner']}")
    print(f"Confidence Level: {analysis['confidence_level']}")
    
    if 'statistical_results' in analysis:
        stats = analysis['statistical_results']
        print(f"Variant A CTR: {stats['variant_a_ctr']:.3f}")
        print(f"Variant B CTR: {stats['variant_b_ctr']:.3f}")
        print(f"Lift: {stats['lift_percentage']:.1f}%")
        print(f"Statistically Significant: {stats['is_significant']}")
    
    print(f"Recommendations:")
    for rec in analysis.get('recommendations', []):
        print(f"  • {rec}")


def example_4_batch_processing():
    """
    Example 4: Batch processing multiple videos
    """
    print("\nExample 4: Batch Processing")
    print("=" * 50)
    
    # Initialize components once for efficiency
    processor = VideoProcessor(whisper_model="tiny")  # Faster model for batch processing
    sentiment_analyzer = SentimentAnalyzer(use_transformers=False)
    highlights_extractor = HighlightsExtractor()
    content_optimizer = ContentOptimizer()
    
    # Sample video files (replace with your actual video directory)
    video_directory = "videos/"
    output_directory = "results/"
    
    # Create output directory
    os.makedirs(output_directory, exist_ok=True)
    
    if not os.path.exists(video_directory):
        print(f"Video directory not found: {video_directory}")
        print("Creating sample directory structure...")
        os.makedirs(video_directory, exist_ok=True)
        print("Please add video files to the 'videos/' directory")
        return
    
    # Get all video files
    video_files = [f for f in os.listdir(video_directory) 
                   if f.lower().endswith(('.mp4', '.avi', '.mov', '.mkv'))]
    
    if not video_files:
        print("No video files found in directory")
        return
    
    print(f"Found {len(video_files)} video files to process")
    
    batch_results = []
    
    for i, video_file in enumerate(video_files, 1):
        print(f"\nProcessing {i}/{len(video_files)}: {video_file}")
        
        try:
            video_path = os.path.join(video_directory, video_file)
            
            # Process video
            video_analysis = processor.process_video(video_path)
            
            # Quick analysis (simplified for batch processing)
            sentiment_analysis = sentiment_analyzer.analyze_transcript(
                video_analysis['transcript'],
                video_analysis['audio_features']
            )
            
            highlights = highlights_extractor.extract_highlights(
                video_analysis, sentiment_analysis, num_highlights=2
            )
            
            optimization = content_optimizer.optimize_content(
                video_analysis, sentiment_analysis, highlights
            )
            
            # Compile results
            result = {
                'video_file': video_file,
                'duration': video_analysis['metadata']['duration'],
                'viral_moments': len(sentiment_analysis.get('viral_moments', [])),
                'top_title': optimization['titles'][0] if optimization['titles'] else None,
                'highlights_count': len(highlights),
                'sentiment_summary': sentiment_analysis.get('sentiment_summary', '')
            }
            
            batch_results.append(result)
            
            # Save individual result
            output_file = os.path.join(output_directory, f"{video_file}_results.json")
            with open(output_file, 'w') as f:
                json.dump({
                    'video_analysis': video_analysis,
                    'sentiment_analysis': sentiment_analysis,
                    'highlights': highlights,
                    'optimization': optimization
                }, f, indent=2)
            
            print(f"  ✓ Processed successfully")
            
        except Exception as e:
            print(f"  ✗ Error processing {video_file}: {e}")
            batch_results.append({
                'video_file': video_file,
                'error': str(e)
            })
    
    # Save batch summary
    summary_file = os.path.join(output_directory, "batch_summary.json")
    with open(summary_file, 'w') as f:
        json.dump(batch_results, f, indent=2)
    
    print(f"\nBatch processing completed!")
    print(f"Results saved to: {output_directory}")
    print(f"Summary saved to: {summary_file}")
    
    # Print summary statistics
    successful = [r for r in batch_results if 'error' not in r]
    failed = [r for r in batch_results if 'error' in r]
    
    print(f"\nSummary:")
    print(f"  Successful: {len(successful)}")
    print(f"  Failed: {len(failed)}")
    
    if successful:
        avg_duration = sum(r['duration'] for r in successful) / len(successful)
        total_viral_moments = sum(r['viral_moments'] for r in successful)
        print(f"  Average duration: {avg_duration:.1f} seconds")
        print(f"  Total viral moments found: {total_viral_moments}")


def example_5_custom_configuration():
    """
    Example 5: Custom configuration and advanced usage
    """
    print("\nExample 5: Custom Configuration")
    print("=" * 50)
    
    # Custom video processor with specific settings
    processor = VideoProcessor(whisper_model="small")  # Better accuracy
    
    # Custom sentiment analyzer with transformer models
    sentiment_analyzer = SentimentAnalyzer(use_transformers=True)
    
    # Custom highlights extractor with different duration settings
    highlights_extractor = HighlightsExtractor(
        min_clip_duration=20,  # Longer minimum clips
        max_clip_duration=90   # Longer maximum clips
    )
    
    # Custom A/B test optimizer with different confidence level
    ab_optimizer = ABTestOptimizer()
    ab_optimizer.confidence_level = 0.99  # Higher confidence requirement
    ab_optimizer.minimum_sample_size = 200  # Larger minimum sample size
    
    print("Custom configuration set up:")
    print(f"  Whisper model: {processor.whisper_model}")
    print(f"  Transformer models: {sentiment_analyzer.use_transformers}")
    print(f"  Clip duration range: {highlights_extractor.min_clip_duration}-{highlights_extractor.max_clip_duration}s")
    print(f"  A/B test confidence: {ab_optimizer.confidence_level}")
    
    # Example of custom content optimization
    print("\nCustom content optimization example:")
    
    # Sample data for demonstration
    sample_transcript = {
        'full_text': 'This is an amazing discovery that will change everything we know about science!',
        'segments': [
            {'start': 0, 'end': 5, 'text': 'This is an amazing discovery'},
            {'start': 5, 'end': 10, 'text': 'that will change everything'},
            {'start': 10, 'end': 15, 'text': 'we know about science!'}
        ]
    }
    
    sample_audio = {
        'rms_energy': {'values': [0.1, 0.2, 0.15, 0.3, 0.25], 'mean': 0.2, 'std': 0.08},
        'frame_times': [0, 1, 2, 3, 4]
    }
    
    # Run sentiment analysis
    sentiment_results = sentiment_analyzer.analyze_transcript(sample_transcript, sample_audio)
    
    print(f"Sentiment analysis completed:")
    print(f"  Viral moments found: {len(sentiment_results.get('viral_moments', []))}")
    print(f"  Overall sentiment: {sentiment_results.get('overall_sentiment', {}).get('vader_compound', 0):.2f}")
    
    # Generate custom highlights
    sample_video_analysis = {
        'transcript': sample_transcript,
        'metadata': {'duration': 15},
        'audio_features': sample_audio,
        'visual_features': {'scene_changes': []}
    }
    
    highlights = highlights_extractor.extract_highlights(
        sample_video_analysis, sentiment_results, num_highlights=2
    )
    
    print(f"Custom highlights extracted: {len(highlights)}")
    for highlight in highlights:
        print(f"  {highlight['start']}-{highlight['end']}: {highlight['caption']}")


def main():
    """
    Run all examples
    """
    print("Video Optimizer Usage Examples")
    print("=" * 60)
    print("This script demonstrates various ways to use the video optimization system.")
    print("Note: Some examples require actual video files or API credentials.")
    print()
    
    # Run examples
    try:
        example_1_basic_video_processing()
        example_2_youtube_integration()
        example_3_ab_testing_workflow()
        example_4_batch_processing()
        example_5_custom_configuration()
        
        print("\n" + "=" * 60)
        print("All examples completed!")
        print("Check the generated files and console output for results.")
        
    except KeyboardInterrupt:
        print("\nExamples interrupted by user")
    except Exception as e:
        print(f"\nError running examples: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()