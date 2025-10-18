"""
Highlights and Shorts Extraction Module
=====================================

Extracts viral-potential short clips from videos based on sentiment analysis,
audio energy, visual cues, and engagement patterns.
"""

import logging
from typing import Dict, List, Tuple, Any, Optional
import numpy as np
from datetime import timedelta
import json

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class HighlightsExtractor:
    """
    Extracts short clips with high viral potential from analyzed video content.
    Combines sentiment analysis, audio features, and visual cues to identify
    the most engaging moments suitable for short-form content.
    """
    
    def __init__(self, min_clip_duration: int = 10, max_clip_duration: int = 60):
        """
        Initialize the highlights extractor.
        
        Args:
            min_clip_duration: Minimum duration for clips in seconds
            max_clip_duration: Maximum duration for clips in seconds
        """
        self.min_clip_duration = min_clip_duration
        self.max_clip_duration = max_clip_duration
    
    def extract_highlights(self, video_analysis: Dict[str, Any], 
                          sentiment_analysis: Dict[str, Any],
                          num_highlights: int = 5) -> List[Dict[str, Any]]:
        """
        Extract the best highlights from analyzed video content.
        
        Args:
            video_analysis: Results from VideoProcessor
            sentiment_analysis: Results from SentimentAnalyzer
            num_highlights: Number of highlights to extract
            
        Returns:
            List of highlight clips with metadata
        """
        logger.info(f"Extracting {num_highlights} highlights from video analysis...")
        
        # Get viral moments from sentiment analysis
        viral_moments = sentiment_analysis.get('viral_moments', [])
        segment_analysis = sentiment_analysis.get('segment_analysis', [])
        
        if not viral_moments and not segment_analysis:
            logger.warning("No analysis data available for highlight extraction")
            return []
        
        # Score all potential clips
        potential_clips = self._identify_potential_clips(
            viral_moments, segment_analysis, video_analysis
        )
        
        # Remove overlapping clips and optimize selection
        optimized_clips = self._optimize_clip_selection(potential_clips, num_highlights)
        
        # Generate metadata for each clip
        highlights = []
        for i, clip in enumerate(optimized_clips[:num_highlights]):
            highlight = self._generate_highlight_metadata(clip, i + 1, video_analysis)
            highlights.append(highlight)
        
        logger.info(f"Successfully extracted {len(highlights)} highlights")
        return highlights
    
    def _identify_potential_clips(self, viral_moments: List[Dict[str, Any]],
                                 segment_analysis: List[Dict[str, Any]],
                                 video_analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Identify all potential clip segments based on various criteria."""
        potential_clips = []
        
        # Process viral moments first (highest priority)
        for moment in viral_moments:
            clips = self._create_clips_from_moment(moment, segment_analysis, 'viral_moment')
            potential_clips.extend(clips)
        
        # Process high-engagement segments
        high_engagement_segments = [
            seg for seg in segment_analysis 
            if seg.get('engagement_score', 0) > 0.6
        ]
        
        for segment in high_engagement_segments:
            clips = self._create_clips_from_segment(segment, segment_analysis, 'high_engagement')
            potential_clips.extend(clips)
        
        # Process audio energy peaks
        audio_features = video_analysis.get('audio_features', {})
        if 'rms_energy' in audio_features:
            energy_peaks = self._find_audio_energy_peaks(audio_features, segment_analysis)
            for peak in energy_peaks:
                clips = self._create_clips_from_segment(peak, segment_analysis, 'energy_peak')
                potential_clips.extend(clips)
        
        # Process scene changes (visual interest)
        visual_features = video_analysis.get('visual_features', {})
        if 'scene_changes' in visual_features:
            scene_clips = self._create_clips_from_scene_changes(
                visual_features['scene_changes'], segment_analysis
            )
            potential_clips.extend(scene_clips)
        
        # Remove duplicates and sort by score
        potential_clips = self._deduplicate_clips(potential_clips)
        potential_clips.sort(key=lambda x: x['score'], reverse=True)
        
        return potential_clips
    
    def _create_clips_from_moment(self, moment: Dict[str, Any],
                                 segment_analysis: List[Dict[str, Any]],
                                 clip_type: str) -> List[Dict[str, Any]]:
        """Create potential clips from a viral moment."""
        clips = []
        
        start_time = moment['start']
        end_time = moment['end']
        base_score = moment.get('viral_score', 0.5)
        
        # Try different clip durations around this moment
        for duration in [15, 30, 45, 60]:
            if duration > self.max_clip_duration:
                continue
            
            # Center the clip around the moment
            moment_center = (start_time + end_time) / 2
            clip_start = max(0, moment_center - duration / 2)
            clip_end = clip_start + duration
            
            # Adjust to align with sentence boundaries if possible
            adjusted_times = self._align_to_sentence_boundaries(
                clip_start, clip_end, segment_analysis
            )
            
            if adjusted_times:
                clip_start, clip_end = adjusted_times
            
            # Calculate clip score
            clip_score = self._calculate_clip_score(
                clip_start, clip_end, segment_analysis, base_score, clip_type
            )
            
            clips.append({
                'start': clip_start,
                'end': clip_end,
                'duration': clip_end - clip_start,
                'score': clip_score,
                'type': clip_type,
                'source_moment': moment,
                'reasons': moment.get('reasons', [])
            })
        
        return clips
    
    def _create_clips_from_segment(self, segment: Dict[str, Any],
                                  segment_analysis: List[Dict[str, Any]],
                                  clip_type: str) -> List[Dict[str, Any]]:
        """Create potential clips from a high-engagement segment."""
        clips = []
        
        segment_start = segment['start']
        segment_end = segment['end']
        base_score = segment.get('engagement_score', 0.5)
        
        # Try to extend the segment to create clips of different lengths
        for duration in [20, 35, 50]:
            if duration > self.max_clip_duration:
                continue
            
            # Try starting from the segment start
            clip_start = segment_start
            clip_end = min(clip_start + duration, segment_start + self.max_clip_duration)
            
            # Also try centering around the segment
            segment_center = (segment_start + segment_end) / 2
            alt_start = max(0, segment_center - duration / 2)
            alt_end = alt_start + duration
            
            for start, end in [(clip_start, clip_end), (alt_start, alt_end)]:
                if end - start >= self.min_clip_duration:
                    # Align to sentence boundaries
                    adjusted_times = self._align_to_sentence_boundaries(
                        start, end, segment_analysis
                    )
                    
                    if adjusted_times:
                        start, end = adjusted_times
                    
                    clip_score = self._calculate_clip_score(
                        start, end, segment_analysis, base_score, clip_type
                    )
                    
                    clips.append({
                        'start': start,
                        'end': end,
                        'duration': end - start,
                        'score': clip_score,
                        'type': clip_type,
                        'source_segment': segment
                    })
        
        return clips
    
    def _find_audio_energy_peaks(self, audio_features: Dict[str, Any],
                                segment_analysis: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Find segments with high audio energy peaks."""
        if 'rms_energy' not in audio_features or 'frame_times' not in audio_features:
            return []
        
        rms_values = np.array(audio_features['rms_energy']['values'])
        frame_times = np.array(audio_features['frame_times'])
        
        # Find peaks in RMS energy
        mean_rms = np.mean(rms_values)
        std_rms = np.std(rms_values)
        threshold = mean_rms + 1.5 * std_rms
        
        peak_indices = []
        for i in range(1, len(rms_values) - 1):
            if (rms_values[i] > threshold and 
                rms_values[i] > rms_values[i-1] and 
                rms_values[i] > rms_values[i+1]):
                peak_indices.append(i)
        
        # Convert to time-based peaks and match with segments
        energy_peaks = []
        for idx in peak_indices:
            peak_time = frame_times[idx]
            
            # Find corresponding segment
            for segment in segment_analysis:
                if segment['start'] <= peak_time <= segment['end']:
                    energy_peaks.append({
                        'start': segment['start'],
                        'end': segment['end'],
                        'text': segment['text'],
                        'engagement_score': segment['engagement_score'] + 0.2,  # Boost for energy
                        'peak_time': peak_time,
                        'peak_energy': float(rms_values[idx])
                    })
                    break
        
        return energy_peaks
    
    def _create_clips_from_scene_changes(self, scene_changes: List[Dict[str, Any]],
                                        segment_analysis: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Create clips around significant scene changes."""
        clips = []
        
        for scene_change in scene_changes:
            change_time = scene_change['time']
            
            # Create clips around scene changes (visual interest)
            for duration in [25, 40]:
                if duration > self.max_clip_duration:
                    continue
                
                # Center around scene change
                clip_start = max(0, change_time - duration / 3)  # Start a bit before
                clip_end = clip_start + duration
                
                # Align to sentence boundaries
                adjusted_times = self._align_to_sentence_boundaries(
                    clip_start, clip_end, segment_analysis
                )
                
                if adjusted_times:
                    clip_start, clip_end = adjusted_times
                
                clip_score = self._calculate_clip_score(
                    clip_start, clip_end, segment_analysis, 0.4, 'scene_change'
                )
                
                clips.append({
                    'start': clip_start,
                    'end': clip_end,
                    'duration': clip_end - clip_start,
                    'score': clip_score,
                    'type': 'scene_change',
                    'scene_change': scene_change
                })
        
        return clips
    
    def _align_to_sentence_boundaries(self, start_time: float, end_time: float,
                                     segment_analysis: List[Dict[str, Any]]) -> Optional[Tuple[float, float]]:
        """Align clip boundaries to sentence/segment boundaries for better flow."""
        # Find segments that overlap with the desired time range
        overlapping_segments = []
        for segment in segment_analysis:
            if (segment['start'] < end_time and segment['end'] > start_time):
                overlapping_segments.append(segment)
        
        if not overlapping_segments:
            return None
        
        # Try to start at the beginning of a segment
        best_start = start_time
        for segment in overlapping_segments:
            if abs(segment['start'] - start_time) < 3:  # Within 3 seconds
                best_start = segment['start']
                break
        
        # Try to end at the end of a segment
        best_end = end_time
        for segment in reversed(overlapping_segments):
            if abs(segment['end'] - end_time) < 3:  # Within 3 seconds
                best_end = segment['end']
                break
        
        # Ensure minimum duration
        if best_end - best_start >= self.min_clip_duration:
            return best_start, best_end
        
        return None
    
    def _calculate_clip_score(self, start_time: float, end_time: float,
                             segment_analysis: List[Dict[str, Any]],
                             base_score: float, clip_type: str) -> float:
        """Calculate overall score for a potential clip."""
        # Find segments within the clip
        clip_segments = []
        for segment in segment_analysis:
            if segment['start'] >= start_time and segment['end'] <= end_time:
                clip_segments.append(segment)
            elif segment['start'] < end_time and segment['end'] > start_time:
                # Partial overlap
                clip_segments.append(segment)
        
        if not clip_segments:
            return base_score * 0.5
        
        # Calculate weighted average engagement
        total_duration = 0
        weighted_engagement = 0
        
        for segment in clip_segments:
            # Calculate overlap duration
            overlap_start = max(segment['start'], start_time)
            overlap_end = min(segment['end'], end_time)
            overlap_duration = max(0, overlap_end - overlap_start)
            
            if overlap_duration > 0:
                total_duration += overlap_duration
                weighted_engagement += segment['engagement_score'] * overlap_duration
        
        if total_duration > 0:
            avg_engagement = weighted_engagement / total_duration
        else:
            avg_engagement = 0.3
        
        # Combine base score with average engagement
        clip_score = (base_score * 0.6) + (avg_engagement * 0.4)
        
        # Bonus for optimal duration
        duration = end_time - start_time
        if 20 <= duration <= 40:  # Sweet spot for short content
            clip_score += 0.1
        elif duration < self.min_clip_duration or duration > self.max_clip_duration:
            clip_score -= 0.2
        
        # Type-specific bonuses
        type_bonuses = {
            'viral_moment': 0.2,
            'high_engagement': 0.1,
            'energy_peak': 0.15,
            'scene_change': 0.05
        }
        
        clip_score += type_bonuses.get(clip_type, 0)
        
        return min(clip_score, 1.0)
    
    def _deduplicate_clips(self, clips: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Remove overlapping clips, keeping the highest-scored ones."""
        if not clips:
            return []
        
        # Sort by score (highest first)
        clips.sort(key=lambda x: x['score'], reverse=True)
        
        deduplicated = []
        
        for clip in clips:
            # Check if this clip overlaps significantly with any already selected clip
            overlaps = False
            for selected in deduplicated:
                overlap = self._calculate_overlap(clip, selected)
                if overlap > 0.5:  # More than 50% overlap
                    overlaps = True
                    break
            
            if not overlaps:
                deduplicated.append(clip)
        
        return deduplicated
    
    def _calculate_overlap(self, clip1: Dict[str, Any], clip2: Dict[str, Any]) -> float:
        """Calculate the overlap ratio between two clips."""
        start1, end1 = clip1['start'], clip1['end']
        start2, end2 = clip2['start'], clip2['end']
        
        # Calculate overlap
        overlap_start = max(start1, start2)
        overlap_end = min(end1, end2)
        overlap_duration = max(0, overlap_end - overlap_start)
        
        # Calculate union
        union_start = min(start1, start2)
        union_end = max(end1, end2)
        union_duration = union_end - union_start
        
        if union_duration == 0:
            return 0
        
        return overlap_duration / union_duration
    
    def _optimize_clip_selection(self, clips: List[Dict[str, Any]], 
                                num_clips: int) -> List[Dict[str, Any]]:
        """Optimize clip selection to maximize diversity and quality."""
        if len(clips) <= num_clips:
            return clips
        
        # Start with the highest-scored clip
        selected = [clips[0]]
        remaining = clips[1:]
        
        while len(selected) < num_clips and remaining:
            best_clip = None
            best_score = -1
            
            for clip in remaining:
                # Calculate diversity bonus (prefer clips that don't overlap much)
                diversity_bonus = 0
                for selected_clip in selected:
                    overlap = self._calculate_overlap(clip, selected_clip)
                    diversity_bonus += (1 - overlap) * 0.1
                
                # Combined score with diversity
                combined_score = clip['score'] + diversity_bonus
                
                if combined_score > best_score:
                    best_score = combined_score
                    best_clip = clip
            
            if best_clip:
                selected.append(best_clip)
                remaining.remove(best_clip)
            else:
                break
        
        return selected
    
    def _generate_highlight_metadata(self, clip: Dict[str, Any], 
                                   clip_number: int,
                                   video_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive metadata for a highlight clip."""
        start_time = clip['start']
        end_time = clip['end']
        duration = clip['duration']
        
        # Format timestamps
        start_formatted = self._format_timestamp(start_time)
        end_formatted = self._format_timestamp(end_time)
        
        # Extract text content for the clip
        transcript_segments = video_analysis.get('transcript', {}).get('segments', [])
        clip_text = self._extract_clip_text(start_time, end_time, transcript_segments)
        
        # Generate caption
        caption = self._generate_caption(clip_text, clip)
        
        # Generate mini-script
        mini_script = self._generate_mini_script(clip_text, clip)
        
        # Determine best platform
        best_platform = self._determine_best_platform(duration, clip)
        
        # Calculate virality potential
        virality_score = self._calculate_virality_potential(clip, clip_text)
        
        highlight = {
            'start': start_formatted,
            'end': end_formatted,
            'start_seconds': start_time,
            'end_seconds': end_time,
            'duration': duration,
            'caption': caption,
            'mini_script': mini_script,
            'text_content': clip_text,
            'score': clip['score'],
            'type': clip['type'],
            'virality_score': virality_score,
            'best_platform': best_platform,
            'reasons': clip.get('reasons', []),
            'clip_number': clip_number
        }
        
        return highlight
    
    def _extract_clip_text(self, start_time: float, end_time: float,
                          segments: List[Dict[str, Any]]) -> str:
        """Extract text content for the clip timespan."""
        clip_texts = []
        
        for segment in segments:
            # Check if segment overlaps with clip
            if segment['start'] < end_time and segment['end'] > start_time:
                clip_texts.append(segment['text'].strip())
        
        return ' '.join(clip_texts)
    
    def _generate_caption(self, clip_text: str, clip: Dict[str, Any]) -> str:
        """Generate an engaging caption for the clip."""
        # Extract key phrases
        words = clip_text.split()
        
        if len(words) <= 8:
            return clip_text
        
        # Try to find the most engaging sentence or phrase
        sentences = [s.strip() for s in clip_text.split('.') if s.strip()]
        
        if sentences:
            # Prefer shorter, more impactful sentences
            best_sentence = min(sentences, key=len)
            if len(best_sentence.split()) <= 12:
                return best_sentence
        
        # Fall back to first few words with ellipsis
        return ' '.join(words[:10]) + ('...' if len(words) > 10 else '')
    
    def _generate_mini_script(self, clip_text: str, clip: Dict[str, Any]) -> str:
        """Generate a mini-script suitable for short-form narration."""
        clip_type = clip.get('type', '')
        
        # Template-based approach based on clip type
        if clip_type == 'viral_moment':
            if '?' in clip_text:
                return f"Wait, did you hear that? {clip_text[:50]}..."
            else:
                return f"This moment is incredible! {clip_text[:50]}..."
        
        elif clip_type == 'high_engagement':
            return f"Pay attention to this: {clip_text[:50]}..."
        
        elif clip_type == 'energy_peak':
            return f"The energy here is unmatched! {clip_text[:50]}..."
        
        else:
            # Generic engaging opener
            openers = [
                "You won't believe this:",
                "This is amazing:",
                "Watch this closely:",
                "Here's the best part:"
            ]
            
            # Choose opener based on content
            if any(word in clip_text.lower() for word in ['amazing', 'incredible', 'wow']):
                opener = "You won't believe this:"
            elif '!' in clip_text:
                opener = "This is amazing:"
            else:
                opener = "Watch this closely:"
            
            return f"{opener} {clip_text[:50]}..."
    
    def _determine_best_platform(self, duration: float, clip: Dict[str, Any]) -> str:
        """Determine the best platform for this clip."""
        if duration <= 15:
            return "TikTok"
        elif duration <= 30:
            return "TikTok/Instagram Reels"
        elif duration <= 60:
            return "YouTube Shorts/Instagram Reels"
        else:
            return "YouTube Shorts"
    
    def _calculate_virality_potential(self, clip: Dict[str, Any], clip_text: str) -> float:
        """Calculate the virality potential of the clip."""
        base_score = clip['score']
        
        # Text-based factors
        text_lower = clip_text.lower()
        
        # Viral keywords
        viral_keywords = ['amazing', 'incredible', 'unbelievable', 'shocking', 'wow', 'omg']
        viral_boost = sum(0.05 for keyword in viral_keywords if keyword in text_lower)
        
        # Questions and exclamations
        engagement_boost = 0
        if '?' in clip_text:
            engagement_boost += 0.1
        if '!' in clip_text:
            engagement_boost += 0.05
        
        # Duration sweet spot
        duration_boost = 0
        if 15 <= clip['duration'] <= 30:
            duration_boost = 0.1
        elif 30 <= clip['duration'] <= 45:
            duration_boost = 0.05
        
        # Type bonus
        type_bonus = {
            'viral_moment': 0.2,
            'high_engagement': 0.1,
            'energy_peak': 0.15,
            'scene_change': 0.05
        }.get(clip['type'], 0)
        
        virality_score = base_score + viral_boost + engagement_boost + duration_boost + type_bonus
        
        return min(virality_score, 1.0)
    
    @staticmethod
    def _format_timestamp(seconds: float) -> str:
        """Format seconds as MM:SS or HH:MM:SS."""
        if seconds < 3600:  # Less than 1 hour
            return f"{int(seconds//60):02d}:{int(seconds%60):02d}"
        else:
            hours = int(seconds // 3600)
            minutes = int((seconds % 3600) // 60)
            secs = int(seconds % 60)
            return f"{hours:02d}:{minutes:02d}:{secs:02d}"