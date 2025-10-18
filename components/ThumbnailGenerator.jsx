import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Image, Palette, Type, Zap, Download, Eye, Star } from 'lucide-react';

const ThumbnailGenerator = ({ analysisResults, onComplete }) => {
  const [thumbnails, setThumbnails] = useState([]);
  const [isGenerating, setIsGenerating] = useState(false);
  const [selectedThumbnails, setSelectedThumbnails] = useState([]);

  React.useEffect(() => {
    generateThumbnailConcepts();
  }, []);

  const generateThumbnailConcepts = async () => {
    setIsGenerating(true);
    
    // Simulate AI generation
    await new Promise(resolve => setTimeout(resolve, 2000));

    const concepts = [
      {
        id: 1,
        concept: "Shock Value with Bold Text",
        overlay_text: "0→100K in 6 MONTHS!",
        style: "Bold red text on bright background with shocked expression",
        color_scheme: "Red and yellow gradient",
        emotional_tone: "Shock and excitement",
        ctr_prediction: 0.89,
        elements: ["Large bold text", "Bright colors", "Shocked face", "Arrow pointing up"],
        description: "High contrast design with bold typography to grab attention and create urgency"
      },
      {
        id: 2,
        concept: "Mystery and Intrigue",
        overlay_text: "The SECRET Nobody Knows",
        style: "Dark background with glowing text and mysterious elements",
        color_scheme: "Dark purple and neon blue",
        emotional_tone: "Curiosity and intrigue",
        ctr_prediction: 0.85,
        elements: ["Glowing text", "Dark background", "Question mark", "Lock icon"],
        description: "Creates curiosity gap to encourage clicks and engagement"
      },
      {
        id: 3,
        concept: "Problem-Solution Focus",
        overlay_text: "Why 99% FAIL",
        style: "Split screen showing problem vs solution",
        color_scheme: "Red and green contrast",
        emotional_tone: "Urgency and hope",
        ctr_prediction: 0.87,
        elements: ["Split screen", "X mark vs checkmark", "Contrasting colors", "Bold statistics"],
        description: "Addresses pain points directly with clear visual solution"
      },
      {
        id: 4,
        concept: "Personal Story Hook",
        overlay_text: "I TRIED THIS for 30 Days",
        style: "Before/after comparison with personal photo",
        color_scheme: "Warm orange and blue",
        emotional_tone: "Relatability and trust",
        ctr_prediction: 0.83,
        elements: ["Personal photo", "Before/after", "Timeline", "Results numbers"],
        description: "Builds trust through personal experience and social proof"
      },
      {
        id: 5,
        concept: "Algorithm Secret Reveal",
        overlay_text: "HIDDEN Algorithm Secret",
        style: "Tech-inspired design with code elements",
        color_scheme: "Matrix green and black",
        emotional_tone: "Exclusivity and insider knowledge",
        ctr_prediction: 0.86,
        elements: ["Code background", "Binary numbers", "Lock icon", "Glowing effects"],
        description: "Appeals to creators seeking insider knowledge and exclusive tips"
      },
      {
        id: 6,
        concept: "Step-by-Step Guide",
        overlay_text: "The 30-Second RULE",
        style: "Clean, educational layout with numbered steps",
        color_scheme: "Blue and white professional",
        emotional_tone: "Educational and actionable",
        ctr_prediction: 0.81,
        elements: ["Numbered steps", "Clean typography", "Professional colors", "Clock icon"],
        description: "Appeals to viewers looking for actionable, educational content"
      }
    ];

    setThumbnails(concepts);
    setIsGenerating(false);
  };

  const toggleThumbnailSelection = (thumbnailId) => {
    setSelectedThumbnails(prev => 
      prev.includes(thumbnailId) 
        ? prev.filter(id => id !== thumbnailId)
        : [...prev, thumbnailId]
    );
  };

  const getColorScheme = (scheme) => {
    const colors = {
      "Red and yellow gradient": "from-red-500 to-yellow-500",
      "Dark purple and neon blue": "from-purple-900 to-blue-500",
      "Red and green contrast": "from-red-500 to-green-500",
      "Warm orange and blue": "from-orange-500 to-blue-500",
      "Matrix green and black": "from-green-500 to-black",
      "Blue and white professional": "from-blue-500 to-white"
    };
    return colors[scheme] || "from-gray-500 to-gray-700";
  };

  const handleComplete = () => {
    onComplete();
  };

  return (
    <div className="max-w-6xl mx-auto">
      <div className="bg-white/10 backdrop-blur-lg rounded-2xl p-8 border border-white/20">
        <h2 className="text-3xl font-bold text-white mb-6 text-center">
          Thumbnail Concepts
        </h2>
        
        <p className="text-blue-200 text-center mb-8 max-w-3xl mx-auto">
          AI-generated thumbnail concepts optimized for maximum click-through rates. Select your favorites for A/B testing.
        </p>

        {isGenerating ? (
          <div className="text-center py-12">
            <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-purple-400 mb-4"></div>
            <p className="text-blue-200 text-lg">Generating thumbnail concepts...</p>
          </div>
        ) : (
          <div className="space-y-8">
            {/* Thumbnail Grid */}
            <div className="grid grid-cols-1 lg:grid-cols-2 xl:grid-cols-3 gap-6">
              {thumbnails.map((thumbnail, index) => (
                <motion.div
                  key={thumbnail.id}
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ delay: index * 0.1 }}
                  className={`bg-white/5 rounded-xl p-6 border-2 transition-all cursor-pointer ${
                    selectedThumbnails.includes(thumbnail.id)
                      ? 'border-blue-400 bg-blue-500/20'
                      : 'border-white/10 hover:border-white/30'
                  }`}
                  onClick={() => toggleThumbnailSelection(thumbnail.id)}
                >
                  {/* Thumbnail Preview */}
                  <div className="mb-4">
                    <div className={`aspect-video rounded-lg bg-gradient-to-br ${getColorScheme(thumbnail.color_scheme)} flex items-center justify-center relative overflow-hidden`}>
                      <div className="text-center text-white p-4">
                        <div className="text-2xl font-bold mb-2">
                          {thumbnail.overlay_text}
                        </div>
                        <div className="text-sm opacity-80">
                          {thumbnail.style}
                        </div>
                      </div>
                      
                      {/* Selection indicator */}
                      {selectedThumbnails.includes(thumbnail.id) && (
                        <div className="absolute top-2 right-2 w-6 h-6 bg-blue-500 rounded-full flex items-center justify-center">
                          <Star className="w-4 h-4 text-white fill-current" />
                        </div>
                      )}
                    </div>
                  </div>

                  {/* Thumbnail Details */}
                  <div className="space-y-3">
                    <div>
                      <h3 className="text-lg font-semibold text-white mb-1">
                        {thumbnail.concept}
                      </h3>
                      <p className="text-sm text-blue-200">
                        {thumbnail.description}
                      </p>
                    </div>

                    <div className="space-y-2">
                      <div className="flex items-center justify-between">
                        <span className="text-sm text-blue-200">CTR Prediction:</span>
                        <div className="flex items-center gap-2">
                          <Zap className="w-4 h-4 text-yellow-400" />
                          <span className="text-white font-semibold">
                            {Math.round(thumbnail.ctr_prediction * 100)}%
                          </span>
                        </div>
                      </div>
                      
                      <div className="flex items-center justify-between">
                        <span className="text-sm text-blue-200">Tone:</span>
                        <span className="text-white text-sm">{thumbnail.emotional_tone}</span>
                      </div>
                      
                      <div className="flex items-center justify-between">
                        <span className="text-sm text-blue-200">Colors:</span>
                        <span className="text-white text-sm">{thumbnail.color_scheme}</span>
                      </div>
                    </div>

                    {/* Elements */}
                    <div>
                      <p className="text-sm text-blue-200 mb-2">Key Elements:</p>
                      <div className="flex flex-wrap gap-1">
                        {thumbnail.elements.map((element, idx) => (
                          <span
                            key={idx}
                            className="px-2 py-1 bg-white/10 text-white text-xs rounded"
                          >
                            {element}
                          </span>
                        ))}
                      </div>
                    </div>

                    {/* Action Buttons */}
                    <div className="flex gap-2 pt-2">
                      <button
                        onClick={(e) => {
                          e.stopPropagation();
                          // Preview functionality
                        }}
                        className="flex-1 flex items-center justify-center gap-2 px-3 py-2 bg-white/10 hover:bg-white/20 rounded-lg text-sm text-white transition-colors"
                      >
                        <Eye className="w-4 h-4" />
                        Preview
                      </button>
                      <button
                        onClick={(e) => {
                          e.stopPropagation();
                          // Download functionality
                        }}
                        className="flex-1 flex items-center justify-center gap-2 px-3 py-2 bg-white/10 hover:bg-white/20 rounded-lg text-sm text-white transition-colors"
                      >
                        <Download className="w-4 h-4" />
                        Download
                      </button>
                    </div>
                  </div>
                </motion.div>
              ))}
            </div>

            {/* Selection Summary */}
            {selectedThumbnails.length > 0 && (
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                className="bg-white/5 rounded-lg p-6"
              >
                <h3 className="text-lg font-semibold text-white mb-4">Selected Thumbnails</h3>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                  <div className="text-center">
                    <div className="text-2xl font-bold text-blue-400">
                      {selectedThumbnails.length}
                    </div>
                    <div className="text-blue-200">Thumbnails Selected</div>
                  </div>
                  <div className="text-center">
                    <div className="text-2xl font-bold text-green-400">
                      {selectedThumbnails.length > 0 
                        ? Math.round(thumbnails
                            .filter(t => selectedThumbnails.includes(t.id))
                            .reduce((acc, t) => acc + t.ctr_prediction, 0) / selectedThumbnails.length * 100)
                        : 0}%
                    </div>
                    <div className="text-blue-200">Avg CTR Prediction</div>
                  </div>
                  <div className="text-center">
                    <div className="text-2xl font-bold text-purple-400">
                      A/B Test Ready
                    </div>
                    <div className="text-blue-200">Optimization Strategy</div>
                  </div>
                </div>
              </motion.div>
            )}

            {/* Action Buttons */}
            <div className="flex justify-center gap-4">
              <button
                onClick={() => setSelectedThumbnails(thumbnails.map(t => t.id))}
                className="px-6 py-3 bg-blue-500 hover:bg-blue-600 text-white rounded-lg font-semibold transition-colors"
              >
                Select All
              </button>
              <button
                onClick={() => setSelectedThumbnails([])}
                className="px-6 py-3 bg-gray-500 hover:bg-gray-600 text-white rounded-lg font-semibold transition-colors"
              >
                Clear All
              </button>
              <button
                onClick={handleComplete}
                disabled={selectedThumbnails.length < 2}
                className="px-8 py-3 bg-gradient-to-r from-purple-500 to-pink-500 hover:from-purple-600 hover:to-pink-600 text-white rounded-lg font-semibold transition-all disabled:opacity-50 disabled:cursor-not-allowed"
              >
                Continue to A/B Testing
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default ThumbnailGenerator;