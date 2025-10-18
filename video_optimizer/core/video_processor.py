"""
Core Video Processing Module
===========================

Handles video file processing, audio extraction, transcription,
and basic analysis for content optimization.
"""

import os
import logging
from typing import Dict, List, Tuple, Optional, Any
import numpy as np
import cv2
import librosa
import whisper
from moviepy.editor import VideoFileClip
from pydub import AudioSegment
import tempfile
import json
from datetime import timedelta

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class VideoProcessor:
    """
    Main video processing class that handles:
    - Video file loading and validation
    - Audio extraction and preprocessing
    - Speech-to-text transcription
    - Basic audio/visual feature extraction
    """
    
    def __init__(self, whisper_model: str = "base"):
        """
        Initialize the video processor.
        
        Args:
            whisper_model: Whisper model size ('tiny', 'base', 'small', 'medium', 'large')
        """
        self.whisper_model = whisper_model
        self.model = None
        self._load_whisper_model()
    
    def _load_whisper_model(self):
        """Load the Whisper model for transcription."""
        try:
            logger.info(f"Loading Whisper model: {self.whisper_model}")
            self.model = whisper.load_model(self.whisper_model)
            logger.info("Whisper model loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load Whisper model: {e}")
            raise
    
    def process_video(self, video_path: str) -> Dict[str, Any]:
        """
        Main processing function that analyzes a video file.
        
        Args:
            video_path: Path to the video file
            
        Returns:
            Dictionary containing all analysis results
        """
        logger.info(f"Starting video processing: {video_path}")
        
        # Validate video file
        if not self._validate_video_file(video_path):
            raise ValueError(f"Invalid video file: {video_path}")
        
        # Extract basic video metadata
        metadata = self._extract_metadata(video_path)
        
        # Extract and process audio
        audio_data = self._extract_audio(video_path)
        
        # Transcribe audio
        transcript_data = self._transcribe_audio(audio_data['audio_path'])
        
        # Extract audio features
        audio_features = self._extract_audio_features(audio_data['audio_path'])
        
        # Extract visual features
        visual_features = self._extract_visual_features(video_path)
        
        # Combine all results
        results = {
            'metadata': metadata,
            'transcript': transcript_data,
            'audio_features': audio_features,
            'visual_features': visual_features,
            'processing_info': {
                'whisper_model': self.whisper_model,
                'video_path': video_path
            }
        }
        
        # Clean up temporary files
        if os.path.exists(audio_data['audio_path']):
            os.remove(audio_data['audio_path'])
        
        logger.info("Video processing completed successfully")
        return results
    
    def _validate_video_file(self, video_path: str) -> bool:
        """Validate that the video file exists and is readable."""
        if not os.path.exists(video_path):
            logger.error(f"Video file not found: {video_path}")
            return False
        
        # Check if file is readable by trying to open with OpenCV
        try:
            cap = cv2.VideoCapture(video_path)
            if not cap.isOpened():
                logger.error(f"Cannot open video file: {video_path}")
                return False
            cap.release()
            return True
        except Exception as e:
            logger.error(f"Error validating video file: {e}")
            return False
    
    def _extract_metadata(self, video_path: str) -> Dict[str, Any]:
        """Extract basic metadata from the video file."""
        try:
            with VideoFileClip(video_path) as video:
                metadata = {
                    'duration': video.duration,
                    'fps': video.fps,
                    'size': video.size,
                    'aspect_ratio': video.w / video.h if video.h > 0 else 0,
                    'has_audio': video.audio is not None
                }
            return metadata
        except Exception as e:
            logger.error(f"Error extracting metadata: {e}")
            return {}
    
    def _extract_audio(self, video_path: str) -> Dict[str, Any]:
        """Extract audio from video and save as temporary WAV file."""
        try:
            # Create temporary file for audio
            temp_audio = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
            temp_audio_path = temp_audio.name
            temp_audio.close()
            
            # Extract audio using moviepy
            with VideoFileClip(video_path) as video:
                if video.audio is None:
                    raise ValueError("Video has no audio track")
                
                audio = video.audio
                audio.write_audiofile(temp_audio_path, verbose=False, logger=None)
            
            # Get audio info
            audio_segment = AudioSegment.from_wav(temp_audio_path)
            
            return {
                'audio_path': temp_audio_path,
                'duration': len(audio_segment) / 1000.0,  # Convert to seconds
                'sample_rate': audio_segment.frame_rate,
                'channels': audio_segment.channels
            }
            
        except Exception as e:
            logger.error(f"Error extracting audio: {e}")
            raise
    
    def _transcribe_audio(self, audio_path: str) -> Dict[str, Any]:
        """Transcribe audio using Whisper."""
        try:
            logger.info("Starting audio transcription...")
            result = self.model.transcribe(audio_path)
            
            # Format segments with timestamps
            segments = []
            for segment in result['segments']:
                segments.append({
                    'start': segment['start'],
                    'end': segment['end'],
                    'text': segment['text'].strip(),
                    'confidence': segment.get('avg_logprob', 0)
                })
            
            transcript_data = {
                'full_text': result['text'],
                'language': result['language'],
                'segments': segments,
                'word_count': len(result['text'].split())
            }
            
            logger.info(f"Transcription completed. Language: {result['language']}")
            return transcript_data
            
        except Exception as e:
            logger.error(f"Error during transcription: {e}")
            raise
    
    def _extract_audio_features(self, audio_path: str) -> Dict[str, Any]:
        """Extract audio features for energy and emotion analysis."""
        try:
            # Load audio with librosa
            y, sr = librosa.load(audio_path, sr=None)
            
            # Extract features
            features = {}
            
            # Energy/RMS
            rms = librosa.feature.rms(y=y)[0]
            features['rms_energy'] = {
                'values': rms.tolist(),
                'mean': float(np.mean(rms)),
                'std': float(np.std(rms)),
                'max': float(np.max(rms))
            }
            
            # Spectral centroid (brightness)
            spectral_centroids = librosa.feature.spectral_centroid(y=y, sr=sr)[0]
            features['spectral_centroid'] = {
                'values': spectral_centroids.tolist(),
                'mean': float(np.mean(spectral_centroids))
            }
            
            # Zero crossing rate (speech/music distinction)
            zcr = librosa.feature.zero_crossing_rate(y)[0]
            features['zero_crossing_rate'] = {
                'values': zcr.tolist(),
                'mean': float(np.mean(zcr))
            }
            
            # Tempo and beat tracking
            tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
            features['tempo'] = float(tempo)
            features['beat_times'] = (beats * (len(y) / sr) / len(beats)).tolist()
            
            # MFCC features (for voice characteristics)
            mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
            features['mfcc'] = {
                'mean': np.mean(mfccs, axis=1).tolist(),
                'std': np.std(mfccs, axis=1).tolist()
            }
            
            # Frame times for alignment
            hop_length = 512
            frame_times = librosa.frames_to_time(np.arange(len(rms)), sr=sr, hop_length=hop_length)
            features['frame_times'] = frame_times.tolist()
            
            return features
            
        except Exception as e:
            logger.error(f"Error extracting audio features: {e}")
            return {}
    
    def _extract_visual_features(self, video_path: str) -> Dict[str, Any]:
        """Extract basic visual features for scene change detection."""
        try:
            cap = cv2.VideoCapture(video_path)
            
            features = {
                'scene_changes': [],
                'brightness_changes': [],
                'frame_count': int(cap.get(cv2.CAP_PROP_FRAME_COUNT)),
                'fps': cap.get(cv2.CAP_PROP_FPS)
            }
            
            prev_frame = None
            frame_idx = 0
            brightness_values = []
            
            # Sample every 30 frames to avoid processing every frame
            frame_skip = 30
            
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                if frame_idx % frame_skip == 0:
                    # Convert to grayscale for analysis
                    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                    
                    # Calculate brightness
                    brightness = np.mean(gray)
                    brightness_values.append({
                        'frame': frame_idx,
                        'time': frame_idx / features['fps'],
                        'brightness': float(brightness)
                    })
                    
                    # Detect scene changes using histogram comparison
                    if prev_frame is not None:
                        # Calculate histogram difference
                        hist_diff = cv2.compareHist(
                            cv2.calcHist([prev_frame], [0], None, [256], [0, 256]),
                            cv2.calcHist([gray], [0], None, [256], [0, 256]),
                            cv2.HISTCMP_CORREL
                        )
                        
                        # If correlation is low, it's likely a scene change
                        if hist_diff < 0.7:  # Threshold for scene change
                            features['scene_changes'].append({
                                'frame': frame_idx,
                                'time': frame_idx / features['fps'],
                                'correlation': float(hist_diff)
                            })
                    
                    prev_frame = gray
                
                frame_idx += 1
            
            cap.release()
            
            features['brightness_changes'] = brightness_values
            
            return features
            
        except Exception as e:
            logger.error(f"Error extracting visual features: {e}")
            return {}
    
    @staticmethod
    def format_timestamp(seconds: float) -> str:
        """Convert seconds to HH:MM:SS format."""
        return str(timedelta(seconds=int(seconds)))
    
    @staticmethod
    def seconds_to_timestamp(seconds: float) -> str:
        """Convert seconds to MM:SS or HH:MM:SS format."""
        if seconds < 3600:  # Less than 1 hour
            return f"{int(seconds//60):02d}:{int(seconds%60):02d}"
        else:
            hours = int(seconds // 3600)
            minutes = int((seconds % 3600) // 60)
            secs = int(seconds % 60)
            return f"{hours:02d}:{minutes:02d}:{secs:02d}"