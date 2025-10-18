import React, { useState, useCallback } from 'react';
import { motion } from 'framer-motion';
import { Upload, Video, Zap, Target, BarChart3, Download } from 'lucide-react';
import VideoUploader from './VideoUploader';
import VideoAnalyzer from './VideoAnalyzer';
import HighlightsExtractor from './HighlightsExtractor';
import ContentOptimizer from './ContentOptimizer';
import ThumbnailGenerator from './ThumbnailGenerator';
import ABTestRecommender from './ABTestRecommender';
import ResultsExporter from './ResultsExporter';

const VideoContentOptimizer = () => {
  const [currentStep, setCurrentStep] = useState(1);
  const [videoData, setVideoData] = useState(null);
  const [analysisResults, setAnalysisResults] = useState(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);

  const steps = [
    { id: 1, name: 'Upload Video', icon: Upload, description: 'Upload your video or connect YouTube/TikTok' },
    { id: 2, name: 'Analyze Content', icon: Video, description: 'AI analyzes audio, sentiment & engagement' },
    { id: 3, name: 'Extract Highlights', icon: Zap, description: 'Find viral moments and short clips' },
    { id: 4, name: 'Optimize Content', icon: Target, description: 'Generate titles, descriptions & tags' },
    { id: 5, name: 'Create Thumbnails', icon: BarChart3, description: 'Design A/B test thumbnail concepts' },
    { id: 6, name: 'Export Results', icon: Download, description: 'Get your optimization strategy' }
  ];

  const handleVideoUpload = useCallback((data) => {
    setVideoData(data);
    setCurrentStep(2);
  }, []);

  const handleAnalysisComplete = useCallback((results) => {
    setAnalysisResults(results);
    setCurrentStep(3);
  }, []);

  const handleHighlightsComplete = useCallback(() => {
    setCurrentStep(4);
  }, []);

  const handleOptimizationComplete = useCallback(() => {
    setCurrentStep(5);
  }, []);

  const handleThumbnailsComplete = useCallback(() => {
    setCurrentStep(6);
  }, []);

  const renderCurrentStep = () => {
    switch (currentStep) {
      case 1:
        return <VideoUploader onUpload={handleVideoUpload} />;
      case 2:
        return (
          <VideoAnalyzer 
            videoData={videoData} 
            onAnalysisComplete={handleAnalysisComplete}
            isAnalyzing={isAnalyzing}
            setIsAnalyzing={setIsAnalyzing}
          />
        );
      case 3:
        return (
          <HighlightsExtractor 
            analysisResults={analysisResults}
            onComplete={handleHighlightsComplete}
          />
        );
      case 4:
        return (
          <ContentOptimizer 
            analysisResults={analysisResults}
            onComplete={handleOptimizationComplete}
          />
        );
      case 5:
        return (
          <ThumbnailGenerator 
            analysisResults={analysisResults}
            onComplete={handleThumbnailsComplete}
          />
        );
      case 6:
        return (
          <ABTestRecommender 
            analysisResults={analysisResults}
            onComplete={() => setCurrentStep(1)}
          />
        );
      default:
        return <VideoUploader onUpload={handleVideoUpload} />;
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-900 via-blue-900 to-indigo-900">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <motion.div 
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-center mb-12"
        >
          <h1 className="text-5xl font-bold text-white mb-4">
            Video Content Optimizer
          </h1>
          <p className="text-xl text-blue-200 max-w-3xl mx-auto">
            AI-powered video analysis and optimization for YouTube & TikTok creators. 
            Increase watch time, subscribers, and engagement organically.
          </p>
        </motion.div>

        {/* Progress Steps */}
        <div className="mb-12">
          <div className="flex justify-center">
            <div className="flex items-center space-x-4">
              {steps.map((step, index) => (
                <div key={step.id} className="flex items-center">
                  <motion.div
                    initial={{ scale: 0.8, opacity: 0 }}
                    animate={{ 
                      scale: currentStep >= step.id ? 1.1 : 0.8,
                      opacity: currentStep >= step.id ? 1 : 0.6
                    }}
                    className={`flex items-center justify-center w-12 h-12 rounded-full border-2 ${
                      currentStep >= step.id 
                        ? 'bg-blue-500 border-blue-500 text-white' 
                        : 'border-gray-400 text-gray-400'
                    }`}
                  >
                    <step.icon className="w-6 h-6" />
                  </motion.div>
                  {index < steps.length - 1 && (
                    <div className={`w-16 h-0.5 mx-2 ${
                      currentStep > step.id ? 'bg-blue-500' : 'bg-gray-400'
                    }`} />
                  )}
                </div>
              ))}
            </div>
          </div>
          
          <div className="text-center mt-4">
            <h3 className="text-lg font-semibold text-white">
              {steps[currentStep - 1]?.name}
            </h3>
            <p className="text-blue-200">
              {steps[currentStep - 1]?.description}
            </p>
          </div>
        </div>

        {/* Main Content */}
        <motion.div
          key={currentStep}
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          exit={{ opacity: 0, x: -20 }}
          className="max-w-6xl mx-auto"
        >
          {renderCurrentStep()}
        </motion.div>

        {/* Results Exporter - Always visible when we have results */}
        {analysisResults && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="mt-8"
          >
            <ResultsExporter analysisResults={analysisResults} />
          </motion.div>
        )}
      </div>
    </div>
  );
};

export default VideoContentOptimizer;