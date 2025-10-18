import React, { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { motion } from 'framer-motion';
import { Upload, Video, Youtube, Music, Link, AlertCircle } from 'lucide-react';

const VideoUploader = ({ onUpload }) => {
  const [uploadMethod, setUploadMethod] = useState('file');
  const [youtubeUrl, setYoutubeUrl] = useState('');
  const [tiktokUrl, setTiktokUrl] = useState('');
  const [isProcessing, setIsProcessing] = useState(false);
  const [error, setError] = useState('');

  const onDrop = useCallback((acceptedFiles) => {
    const file = acceptedFiles[0];
    if (file) {
      setIsProcessing(true);
      setError('');
      
      // Simulate processing
      setTimeout(() => {
        const videoData = {
          type: 'file',
          file: file,
          name: file.name,
          size: file.size,
          duration: null, // Would be extracted from video metadata
          url: URL.createObjectURL(file)
        };
        
        onUpload(videoData);
        setIsProcessing(false);
      }, 2000);
    }
  }, [onUpload]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'video/*': ['.mp4', '.mov', '.avi', '.mkv', '.webm']
    },
    maxFiles: 1,
    maxSize: 500 * 1024 * 1024 // 500MB
  });

  const handleYoutubeSubmit = async () => {
    if (!youtubeUrl) {
      setError('Please enter a YouTube URL');
      return;
    }
    
    setIsProcessing(true);
    setError('');
    
    try {
      // Simulate YouTube API call
      await new Promise(resolve => setTimeout(resolve, 2000));
      
      const videoData = {
        type: 'youtube',
        url: youtubeUrl,
        title: 'Sample YouTube Video',
        description: 'This would be fetched from YouTube API',
        duration: '10:30',
        thumbnail: 'https://img.youtube.com/vi/dQw4w9WgXcQ/maxresdefault.jpg'
      };
      
      onUpload(videoData);
    } catch (err) {
      setError('Failed to process YouTube video. Please check the URL.');
    } finally {
      setIsProcessing(false);
    }
  };

  const handleTiktokSubmit = async () => {
    if (!tiktokUrl) {
      setError('Please enter a TikTok URL');
      return;
    }
    
    setIsProcessing(true);
    setError('');
    
    try {
      // Simulate TikTok API call
      await new Promise(resolve => setTimeout(resolve, 2000));
      
      const videoData = {
        type: 'tiktok',
        url: tiktokUrl,
        title: 'Sample TikTok Video',
        description: 'This would be fetched from TikTok API',
        duration: '0:30',
        thumbnail: 'https://p16-sign-va.tiktokcdn-us.com/obj/tos-useast2a-p-0068-tx/1234567890'
      };
      
      onUpload(videoData);
    } catch (err) {
      setError('Failed to process TikTok video. Please check the URL.');
    } finally {
      setIsProcessing(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto">
      <div className="bg-white/10 backdrop-blur-lg rounded-2xl p-8 border border-white/20">
        <h2 className="text-3xl font-bold text-white mb-6 text-center">
          Upload Your Video
        </h2>
        
        {/* Upload Method Selector */}
        <div className="flex justify-center mb-8">
          <div className="bg-white/10 rounded-lg p-1 flex">
            {[
              { id: 'file', label: 'Upload File', icon: Upload },
              { id: 'youtube', label: 'YouTube URL', icon: Youtube },
              { id: 'tiktok', label: 'TikTok URL', icon: Music }
            ].map((method) => (
              <button
                key={method.id}
                onClick={() => setUploadMethod(method.id)}
                className={`flex items-center px-4 py-2 rounded-md transition-all ${
                  uploadMethod === method.id
                    ? 'bg-blue-500 text-white'
                    : 'text-blue-200 hover:text-white'
                }`}
              >
                <method.icon className="w-5 h-5 mr-2" />
                {method.label}
              </button>
            ))}
          </div>
        </div>

        {/* File Upload */}
        {uploadMethod === 'file' && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="space-y-6"
          >
            <div
              {...getRootProps()}
              className={`border-2 border-dashed rounded-xl p-12 text-center cursor-pointer transition-all ${
                isDragActive
                  ? 'border-blue-400 bg-blue-500/20'
                  : 'border-gray-400 hover:border-blue-400'
              } ${isProcessing ? 'pointer-events-none opacity-50' : ''}`}
            >
              <input {...getInputProps()} />
              <Video className="w-16 h-16 text-blue-400 mx-auto mb-4" />
              <h3 className="text-xl font-semibold text-white mb-2">
                {isDragActive ? 'Drop your video here' : 'Drag & drop your video file'}
              </h3>
              <p className="text-blue-200 mb-4">
                or click to browse files
              </p>
              <p className="text-sm text-gray-400">
                Supports MP4, MOV, AVI, MKV, WebM (max 500MB)
              </p>
            </div>
          </motion.div>
        )}

        {/* YouTube URL */}
        {uploadMethod === 'youtube' && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="space-y-6"
          >
            <div className="text-center">
              <Youtube className="w-16 h-16 text-red-500 mx-auto mb-4" />
              <h3 className="text-xl font-semibold text-white mb-2">
                Enter YouTube Video URL
              </h3>
              <p className="text-blue-200 mb-6">
                Paste the YouTube video link to analyze
              </p>
            </div>
            
            <div className="flex gap-4">
              <input
                type="url"
                value={youtubeUrl}
                onChange={(e) => setYoutubeUrl(e.target.value)}
                placeholder="https://www.youtube.com/watch?v=..."
                className="flex-1 px-4 py-3 rounded-lg bg-white/10 border border-white/20 text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
              <button
                onClick={handleYoutubeSubmit}
                disabled={isProcessing}
                className="px-6 py-3 bg-red-500 hover:bg-red-600 text-white rounded-lg font-semibold transition-colors disabled:opacity-50"
              >
                {isProcessing ? 'Processing...' : 'Analyze'}
              </button>
            </div>
          </motion.div>
        )}

        {/* TikTok URL */}
        {uploadMethod === 'tiktok' && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="space-y-6"
          >
            <div className="text-center">
              <Music className="w-16 h-16 text-pink-500 mx-auto mb-4" />
              <h3 className="text-xl font-semibold text-white mb-2">
                Enter TikTok Video URL
              </h3>
              <p className="text-blue-200 mb-6">
                Paste the TikTok video link to analyze
              </p>
            </div>
            
            <div className="flex gap-4">
              <input
                type="url"
                value={tiktokUrl}
                onChange={(e) => setTiktokUrl(e.target.value)}
                placeholder="https://www.tiktok.com/@username/video/..."
                className="flex-1 px-4 py-3 rounded-lg bg-white/10 border border-white/20 text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
              <button
                onClick={handleTiktokSubmit}
                disabled={isProcessing}
                className="px-6 py-3 bg-pink-500 hover:bg-pink-600 text-white rounded-lg font-semibold transition-colors disabled:opacity-50"
              >
                {isProcessing ? 'Processing...' : 'Analyze'}
              </button>
            </div>
          </motion.div>
        )}

        {/* Error Message */}
        {error && (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className="flex items-center gap-2 p-4 bg-red-500/20 border border-red-500/50 rounded-lg text-red-200"
          >
            <AlertCircle className="w-5 h-5" />
            {error}
          </motion.div>
        )}

        {/* Processing Indicator */}
        {isProcessing && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="text-center py-8"
          >
            <div className="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-blue-400 mb-4"></div>
            <p className="text-blue-200">Processing your video...</p>
          </motion.div>
        )}
      </div>
    </div>
  );
};

export default VideoUploader;