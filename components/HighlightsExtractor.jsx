import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Play, Clock, Zap, Target, CheckCircle } from 'lucide-react';

const HighlightsExtractor = ({ analysisResults, onComplete }) => {
  const [selectedHighlights, setSelectedHighlights] = useState([]);
  const [isGenerating, setIsGenerating] = useState(false);

  // Generate highlights based on analysis results
  const generateHighlights = () => {
    if (!analysisResults) return [];

    const highlights = [
      {
        id: 1,
        start: "00:00:15",
        end: "00:00:45",
        duration: 30,
        caption: "Hook: Mind-blowing revelation that hooks viewers",
        mini_script: "You won't believe what I discovered! This one technique changed everything for me...",
        confidence: 0.92,
        type: "hook",
        engagement_score: 0.9
      },
      {
        id: 2,
        start: "00:01:30",
        end: "00:02:15",
        duration: 45,
        caption: "Key insight: The secret technique revealed",
        mini_script: "Here's the exact method I used to grow from 0 to 100k subscribers in 6 months...",
        confidence: 0.88,
        type: "revelation",
        engagement_score: 0.85
      },
      {
        id: 3,
        start: "00:03:45",
        end: "00:04:30",
        duration: 45,
        caption: "Call to action: Subscribe and engagement moment",
        mini_script: "If this helped you, smash that subscribe button and let me know in the comments!",
        confidence: 0.90,
        type: "call_to_action",
        engagement_score: 0.88
      },
      {
        id: 4,
        start: "00:05:20",
        end: "00:06:05",
        duration: 45,
        caption: "Emotional moment: Personal story and connection",
        mini_script: "I remember when I was struggling just like you. This is what changed everything...",
        confidence: 0.87,
        type: "emotional_moment",
        engagement_score: 0.82
      },
      {
        id: 5,
        start: "00:07:10",
        end: "00:07:55",
        duration: 45,
        caption: "Value-packed tip: Actionable advice",
        mini_script: "Here's the exact step-by-step process you need to follow to see results...",
        confidence: 0.89,
        type: "value_tip",
        engagement_score: 0.86
      }
    ];

    return highlights;
  };

  const highlights = generateHighlights();

  const toggleHighlight = (highlightId) => {
    setSelectedHighlights(prev => 
      prev.includes(highlightId) 
        ? prev.filter(id => id !== highlightId)
        : [...prev, highlightId]
    );
  };

  const handleGenerateShorts = async () => {
    setIsGenerating(true);
    
    // Simulate processing
    await new Promise(resolve => setTimeout(resolve, 2000));
    
    setIsGenerating(false);
    onComplete();
  };

  const getTypeColor = (type) => {
    const colors = {
      hook: 'bg-red-500',
      revelation: 'bg-blue-500',
      call_to_action: 'bg-green-500',
      emotional_moment: 'bg-purple-500',
      value_tip: 'bg-orange-500'
    };
    return colors[type] || 'bg-gray-500';
  };

  const getTypeIcon = (type) => {
    const icons = {
      hook: '🎣',
      revelation: '💡',
      call_to_action: '📢',
      emotional_moment: '❤️',
      value_tip: '💎'
    };
    return icons[type] || '⭐';
  };

  return (
    <div className="max-w-6xl mx-auto">
      <div className="bg-white/10 backdrop-blur-lg rounded-2xl p-8 border border-white/20">
        <h2 className="text-3xl font-bold text-white mb-6 text-center">
          Extract Viral Highlights
        </h2>
        
        <p className="text-blue-200 text-center mb-8 max-w-3xl mx-auto">
          AI has identified the most engaging moments in your video. Select the highlights you want to turn into short-form content.
        </p>

        {/* Highlights Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
          {highlights.map((highlight, index) => (
            <motion.div
              key={highlight.id}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
              className={`bg-white/5 rounded-xl p-6 border-2 transition-all cursor-pointer ${
                selectedHighlights.includes(highlight.id)
                  ? 'border-blue-400 bg-blue-500/20'
                  : 'border-white/10 hover:border-white/30'
              }`}
              onClick={() => toggleHighlight(highlight.id)}
            >
              <div className="flex items-start justify-between mb-4">
                <div className="flex items-center gap-3">
                  <div className={`w-8 h-8 rounded-full ${getTypeColor(highlight.type)} flex items-center justify-center text-white text-sm`}>
                    {getTypeIcon(highlight.type)}
                  </div>
                  <div>
                    <h3 className="text-lg font-semibold text-white">
                      {highlight.caption}
                    </h3>
                    <div className="flex items-center gap-2 text-sm text-blue-200">
                      <Clock className="w-4 h-4" />
                      {highlight.start} - {highlight.end} ({highlight.duration}s)
                    </div>
                  </div>
                </div>
                
                <div className="flex items-center gap-2">
                  <div className="text-right">
                    <div className="text-sm text-white font-semibold">
                      {Math.round(highlight.confidence * 100)}%
                    </div>
                    <div className="text-xs text-blue-200">confidence</div>
                  </div>
                  {selectedHighlights.includes(highlight.id) && (
                    <CheckCircle className="w-6 h-6 text-blue-400" />
                  )}
                </div>
              </div>

              <div className="mb-4">
                <p className="text-blue-200 text-sm mb-2">Mini Script:</p>
                <p className="text-white italic">"{highlight.mini_script}"</p>
              </div>

              <div className="flex items-center justify-between">
                <div className="flex items-center gap-4">
                  <div className="flex items-center gap-1">
                    <Zap className="w-4 h-4 text-yellow-400" />
                    <span className="text-sm text-white">
                      {Math.round(highlight.engagement_score * 100)}% engagement
                    </span>
                  </div>
                  <div className="flex items-center gap-1">
                    <Target className="w-4 h-4 text-green-400" />
                    <span className="text-sm text-white capitalize">
                      {highlight.type.replace('_', ' ')}
                    </span>
                  </div>
                </div>
                
                <button
                  onClick={(e) => {
                    e.stopPropagation();
                    // Preview functionality would go here
                  }}
                  className="flex items-center gap-2 px-3 py-1 bg-white/10 hover:bg-white/20 rounded-lg text-sm text-white transition-colors"
                >
                  <Play className="w-4 h-4" />
                  Preview
                </button>
              </div>
            </motion.div>
          ))}
        </div>

        {/* Selection Summary */}
        <div className="bg-white/5 rounded-lg p-6 mb-8">
          <h3 className="text-lg font-semibold text-white mb-4">Selection Summary</h3>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="text-center">
              <div className="text-2xl font-bold text-blue-400">
                {selectedHighlights.length}
              </div>
              <div className="text-blue-200">Highlights Selected</div>
            </div>
            <div className="text-center">
              <div className="text-2xl font-bold text-green-400">
                {selectedHighlights.length * 45}s
              </div>
              <div className="text-blue-200">Total Duration</div>
            </div>
            <div className="text-center">
              <div className="text-2xl font-bold text-purple-400">
                {selectedHighlights.length > 0 ? Math.round(highlights.filter(h => selectedHighlights.includes(h.id)).reduce((acc, h) => acc + h.engagement_score, 0) / selectedHighlights.length * 100) : 0}%
              </div>
              <div className="text-blue-200">Avg Engagement</div>
            </div>
          </div>
        </div>

        {/* Action Buttons */}
        <div className="flex justify-center gap-4">
          <button
            onClick={() => setSelectedHighlights(highlights.map(h => h.id))}
            className="px-6 py-3 bg-blue-500 hover:bg-blue-600 text-white rounded-lg font-semibold transition-colors"
          >
            Select All
          </button>
          <button
            onClick={() => setSelectedHighlights([])}
            className="px-6 py-3 bg-gray-500 hover:bg-gray-600 text-white rounded-lg font-semibold transition-colors"
          >
            Clear All
          </button>
          <button
            onClick={handleGenerateShorts}
            disabled={selectedHighlights.length === 0 || isGenerating}
            className="px-8 py-3 bg-gradient-to-r from-purple-500 to-pink-500 hover:from-purple-600 hover:to-pink-600 text-white rounded-lg font-semibold transition-all disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {isGenerating ? 'Generating...' : `Generate ${selectedHighlights.length} Shorts`}
          </button>
        </div>

        {isGenerating && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="mt-6 text-center"
          >
            <div className="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-purple-400 mb-4"></div>
            <p className="text-blue-200">Creating your viral short-form content...</p>
          </motion.div>
        )}
      </div>
    </div>
  );
};

export default HighlightsExtractor;