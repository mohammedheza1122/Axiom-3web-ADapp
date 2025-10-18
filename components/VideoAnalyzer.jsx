import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Play, Pause, Volume2, Brain, TrendingUp, Clock, BarChart3 } from 'lucide-react';

const VideoAnalyzer = ({ videoData, onAnalysisComplete, isAnalyzing, setIsAnalyzing }) => {
  const [currentTime, setCurrentTime] = useState(0);
  const [duration, setDuration] = useState(0);
  const [isPlaying, setIsPlaying] = useState(false);
  const [analysisProgress, setAnalysisProgress] = useState(0);
  const [analysisResults, setAnalysisResults] = useState(null);

  useEffect(() => {
    if (videoData && !isAnalyzing) {
      startAnalysis();
    }
  }, [videoData]);

  const startAnalysis = async () => {
    setIsAnalyzing(true);
    setAnalysisProgress(0);

    // Simulate analysis steps
    const steps = [
      { name: 'Transcribing audio...', progress: 20 },
      { name: 'Analyzing sentiment...', progress: 40 },
      { name: 'Detecting engagement peaks...', progress: 60 },
      { name: 'Identifying emotional moments...', progress: 80 },
      { name: 'Generating insights...', progress: 100 }
    ];

    for (let i = 0; i < steps.length; i++) {
      await new Promise(resolve => setTimeout(resolve, 1000));
      setAnalysisProgress(steps[i].progress);
    }

    // Generate mock analysis results
    const mockResults = {
      transcript: "Welcome to my channel! Today I'm going to show you something absolutely incredible that will blow your mind. This technique has helped me grow from 0 to 100k subscribers in just 6 months, and I'm going to share it with you today. But first, let me tell you a story about how I discovered this secret...",
      sentiment_summary: "The video shows high energy and excitement throughout, with peaks of enthusiasm during key moments. The creator maintains an engaging, positive tone that builds anticipation and keeps viewers hooked.",
      engagement_peaks: [
        { timestamp: "00:00:15", intensity: 0.9, type: "hook" },
        { timestamp: "00:01:30", intensity: 0.85, type: "revelation" },
        { timestamp: "00:03:45", intensity: 0.92, type: "call_to_action" },
        { timestamp: "00:05:20", intensity: 0.88, type: "emotional_moment" }
      ],
      audio_analysis: {
        average_volume: 0.7,
        volume_variance: 0.3,
        speech_rate: 1.2,
        energy_levels: [0.6, 0.8, 0.9, 0.7, 0.85, 0.9, 0.75, 0.8]
      },
      visual_analysis: {
        scene_changes: 12,
        average_shot_length: 4.2,
        color_vibrancy: 0.8,
        motion_intensity: 0.6
      }
    };

    setAnalysisResults(mockResults);
    setIsAnalyzing(false);
    onAnalysisComplete(mockResults);
  };

  const formatTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = Math.floor(seconds % 60);
    return `${mins}:${secs.toString().padStart(2, '0')}`;
  };

  const handlePlayPause = () => {
    setIsPlaying(!isPlaying);
  };

  const handleSeek = (e) => {
    const rect = e.currentTarget.getBoundingClientRect();
    const clickX = e.clientX - rect.left;
    const newTime = (clickX / rect.width) * duration;
    setCurrentTime(newTime);
  };

  return (
    <div className="max-w-6xl mx-auto">
      <div className="bg-white/10 backdrop-blur-lg rounded-2xl p-8 border border-white/20">
        <h2 className="text-3xl font-bold text-white mb-6 text-center">
          Video Analysis
        </h2>

        {/* Video Player */}
        <div className="mb-8">
          <div className="bg-black rounded-xl overflow-hidden mb-4">
            <div className="relative aspect-video bg-gray-800 flex items-center justify-center">
              {videoData?.type === 'file' ? (
                <video
                  src={videoData.url}
                  className="w-full h-full object-cover"
                  onLoadedMetadata={(e) => setDuration(e.target.duration)}
                  onTimeUpdate={(e) => setCurrentTime(e.target.currentTime)}
                />
              ) : (
                <div className="text-center text-white">
                  <div className="text-6xl mb-4">
                    {videoData?.type === 'youtube' ? '📺' : '🎵'}
                  </div>
                  <p className="text-xl">{videoData?.title}</p>
                  <p className="text-gray-400">{videoData?.duration}</p>
                </div>
              )}
              
              {/* Play/Pause Overlay */}
              <button
                onClick={handlePlayPause}
                className="absolute inset-0 flex items-center justify-center bg-black/30 hover:bg-black/50 transition-colors"
              >
                {isPlaying ? (
                  <Pause className="w-16 h-16 text-white" />
                ) : (
                  <Play className="w-16 h-16 text-white ml-2" />
                )}
              </button>
            </div>
          </div>

          {/* Progress Bar */}
          <div className="flex items-center gap-4">
            <span className="text-white text-sm font-mono">
              {formatTime(currentTime)}
            </span>
            <div
              className="flex-1 h-2 bg-gray-600 rounded-full cursor-pointer"
              onClick={handleSeek}
            >
              <div
                className="h-full bg-blue-500 rounded-full transition-all"
                style={{ width: `${(currentTime / duration) * 100}%` }}
              />
            </div>
            <span className="text-white text-sm font-mono">
              {formatTime(duration)}
            </span>
          </div>
        </div>

        {/* Analysis Progress */}
        {isAnalyzing && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="mb-8"
          >
            <div className="bg-white/5 rounded-lg p-6">
              <div className="flex items-center gap-3 mb-4">
                <Brain className="w-6 h-6 text-blue-400" />
                <h3 className="text-lg font-semibold text-white">AI Analysis in Progress</h3>
              </div>
              
              <div className="w-full bg-gray-700 rounded-full h-3 mb-4">
                <motion.div
                  className="bg-gradient-to-r from-blue-500 to-purple-500 h-3 rounded-full"
                  initial={{ width: 0 }}
                  animate={{ width: `${analysisProgress}%` }}
                  transition={{ duration: 0.5 }}
                />
              </div>
              
              <p className="text-blue-200 text-center">
                {analysisProgress < 20 && 'Transcribing audio...'}
                {analysisProgress >= 20 && analysisProgress < 40 && 'Analyzing sentiment...'}
                {analysisProgress >= 40 && analysisProgress < 60 && 'Detecting engagement peaks...'}
                {analysisProgress >= 60 && analysisProgress < 80 && 'Identifying emotional moments...'}
                {analysisProgress >= 80 && analysisProgress < 100 && 'Generating insights...'}
                {analysisProgress === 100 && 'Analysis complete!'}
              </p>
            </div>
          </motion.div>
        )}

        {/* Analysis Results */}
        {analysisResults && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6"
          >
            {/* Engagement Peaks */}
            <div className="bg-white/5 rounded-lg p-6">
              <div className="flex items-center gap-3 mb-4">
                <TrendingUp className="w-6 h-6 text-green-400" />
                <h3 className="text-lg font-semibold text-white">Engagement Peaks</h3>
              </div>
              <div className="space-y-3">
                {analysisResults.engagement_peaks.map((peak, index) => (
                  <div key={index} className="flex items-center justify-between">
                    <span className="text-blue-200">{peak.timestamp}</span>
                    <div className="flex items-center gap-2">
                      <div className="w-16 h-2 bg-gray-600 rounded-full">
                        <div
                          className="h-full bg-green-400 rounded-full"
                          style={{ width: `${peak.intensity * 100}%` }}
                        />
                      </div>
                      <span className="text-white text-sm">{Math.round(peak.intensity * 100)}%</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Audio Analysis */}
            <div className="bg-white/5 rounded-lg p-6">
              <div className="flex items-center gap-3 mb-4">
                <Volume2 className="w-6 h-6 text-purple-400" />
                <h3 className="text-lg font-semibold text-white">Audio Analysis</h3>
              </div>
              <div className="space-y-3">
                <div className="flex justify-between">
                  <span className="text-blue-200">Average Volume</span>
                  <span className="text-white">{Math.round(analysisResults.audio_analysis.average_volume * 100)}%</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-blue-200">Speech Rate</span>
                  <span className="text-white">{analysisResults.audio_analysis.speech_rate}x</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-blue-200">Energy Variance</span>
                  <span className="text-white">{Math.round(analysisResults.audio_analysis.volume_variance * 100)}%</span>
                </div>
              </div>
            </div>

            {/* Visual Analysis */}
            <div className="bg-white/5 rounded-lg p-6">
              <div className="flex items-center gap-3 mb-4">
                <BarChart3 className="w-6 h-6 text-orange-400" />
                <h3 className="text-lg font-semibold text-white">Visual Analysis</h3>
              </div>
              <div className="space-y-3">
                <div className="flex justify-between">
                  <span className="text-blue-200">Scene Changes</span>
                  <span className="text-white">{analysisResults.visual_analysis.scene_changes}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-blue-200">Avg Shot Length</span>
                  <span className="text-white">{analysisResults.visual_analysis.average_shot_length}s</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-blue-200">Color Vibrancy</span>
                  <span className="text-white">{Math.round(analysisResults.visual_analysis.color_vibrancy * 100)}%</span>
                </div>
              </div>
            </div>
          </motion.div>
        )}

        {/* Transcript Preview */}
        {analysisResults && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="mt-8"
          >
            <div className="bg-white/5 rounded-lg p-6">
              <h3 className="text-lg font-semibold text-white mb-4">Transcript Preview</h3>
              <p className="text-blue-200 leading-relaxed">
                {analysisResults.transcript.substring(0, 200)}...
              </p>
            </div>
          </motion.div>
        )}
      </div>
    </div>
  );
};

export default VideoAnalyzer;