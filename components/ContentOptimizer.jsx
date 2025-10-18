import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Target, Hash, FileText, TrendingUp, Copy, Check, Star } from 'lucide-react';

const ContentOptimizer = ({ analysisResults, onComplete }) => {
  const [titles, setTitles] = useState([]);
  const [description, setDescription] = useState('');
  const [tags, setTags] = useState([]);
  const [isGenerating, setIsGenerating] = useState(false);
  const [copiedItems, setCopiedItems] = useState({});

  useEffect(() => {
    if (analysisResults) {
      generateOptimizedContent();
    }
  }, [analysisResults]);

  const generateOptimizedContent = async () => {
    setIsGenerating(true);

    // Simulate AI generation
    await new Promise(resolve => setTimeout(resolve, 2000));

    // Generate optimized titles
    const generatedTitles = [
      { text: "This Secret Grew My Channel 0→100K in 6 Months!", click_probability: 0.92, style: "shock_value" },
      { text: "The ONE Technique That Changed Everything", click_probability: 0.89, style: "mystery" },
      { text: "Why 99% of Creators Fail (And How to Succeed)", click_probability: 0.87, style: "contrarian" },
      { text: "I Tried This for 30 Days - The Results Shocked Me", click_probability: 0.85, style: "personal_story" },
      { text: "The Hidden Algorithm Secret Nobody Talks About", click_probability: 0.88, style: "insider_knowledge" },
      { text: "From 0 to 100K: My Complete Growth Strategy", click_probability: 0.84, style: "educational" },
      { text: "This ONE Thing Made Me Go Viral (You Can Too)", click_probability: 0.86, style: "social_proof" },
      { text: "The 30-Second Rule That Changed My Life", click_probability: 0.83, style: "specific_benefit" },
      { text: "Why Your Videos Aren't Getting Views (FIX THIS)", click_probability: 0.90, style: "problem_solution" },
      { text: "The Growth Hack That Actually Works in 2024", click_probability: 0.88, style: "timely" }
    ];

    // Generate optimized description
    const generatedDescription = `🚀 Ready to grow your channel from 0 to 100K subscribers? In this video, I'm revealing the exact strategy that helped me achieve massive growth in just 6 months!

📈 What you'll learn:
• The ONE technique that changed everything for my channel
• Why 99% of creators fail (and how to avoid their mistakes)
• The hidden algorithm secret nobody talks about
• Step-by-step process you can implement today
• Real examples and case studies from my journey

💡 This isn't just theory - these are proven strategies that actually work. I've tested everything myself and I'm sharing the results with you.

🔥 If this video helps you grow your channel, make sure to:
✅ Subscribe for more growth tips
✅ Hit the bell to never miss new content
✅ Comment "GROWTH" if you're ready to level up
✅ Share with a creator friend who needs this

#YouTubeGrowth #ContentCreator #SocialMediaMarketing #YouTubeTips #CreatorEconomy #DigitalMarketing #ContentStrategy #YouTubeAlgorithm #GrowthHacking #CreatorTips`;

    // Generate optimized tags
    const generatedTags = [
      "YouTube Growth",
      "Content Creator",
      "Social Media Marketing", 
      "YouTube Tips",
      "Creator Economy",
      "Digital Marketing",
      "Content Strategy",
      "YouTube Algorithm",
      "Growth Hacking",
      "Creator Tips",
      "Video Marketing",
      "Channel Growth",
      "Content Creation",
      "Social Media Tips",
      "Online Business"
    ];

    setTitles(generatedTitles);
    setDescription(generatedDescription);
    setTags(generatedTags);
    setIsGenerating(false);
  };

  const copyToClipboard = async (text, type, index) => {
    try {
      await navigator.clipboard.writeText(text);
      setCopiedItems(prev => ({ ...prev, [`${type}_${index}`]: true }));
      setTimeout(() => {
        setCopiedItems(prev => ({ ...prev, [`${type}_${index}`]: false }));
      }, 2000);
    } catch (err) {
      console.error('Failed to copy text: ', err);
    }
  };

  const getStyleColor = (style) => {
    const colors = {
      shock_value: 'bg-red-500',
      mystery: 'bg-purple-500',
      contrarian: 'bg-orange-500',
      personal_story: 'bg-blue-500',
      insider_knowledge: 'bg-green-500',
      educational: 'bg-indigo-500',
      social_proof: 'bg-pink-500',
      specific_benefit: 'bg-teal-500',
      problem_solution: 'bg-yellow-500',
      timely: 'bg-cyan-500'
    };
    return colors[style] || 'bg-gray-500';
  };

  const handleComplete = () => {
    onComplete();
  };

  return (
    <div className="max-w-6xl mx-auto">
      <div className="bg-white/10 backdrop-blur-lg rounded-2xl p-8 border border-white/20">
        <h2 className="text-3xl font-bold text-white mb-6 text-center">
          Content Optimization
        </h2>
        
        <p className="text-blue-200 text-center mb-8 max-w-3xl mx-auto">
          AI-generated titles, descriptions, and tags optimized for maximum click-through rates and discoverability.
        </p>

        {isGenerating ? (
          <div className="text-center py-12">
            <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-blue-400 mb-4"></div>
            <p className="text-blue-200 text-lg">Generating optimized content...</p>
          </div>
        ) : (
          <div className="space-y-8">
            {/* Titles Section */}
            <div className="bg-white/5 rounded-xl p-6">
              <div className="flex items-center gap-3 mb-6">
                <Target className="w-6 h-6 text-blue-400" />
                <h3 className="text-xl font-semibold text-white">Optimized Titles</h3>
                <span className="text-sm text-blue-200">({titles.length} options)</span>
              </div>
              
              <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
                {titles.map((title, index) => (
                  <motion.div
                    key={index}
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: index * 0.1 }}
                    className="bg-white/5 rounded-lg p-4 border border-white/10 hover:border-white/30 transition-all"
                  >
                    <div className="flex items-start justify-between mb-3">
                      <div className="flex-1">
                        <p className="text-white font-medium mb-2">{title.text}</p>
                        <div className="flex items-center gap-2">
                          <div className="flex items-center gap-1">
                            <TrendingUp className="w-4 h-4 text-green-400" />
                            <span className="text-sm text-green-400">
                              {Math.round(title.click_probability * 100)}% CTR
                            </span>
                          </div>
                          <div className={`px-2 py-1 rounded text-xs text-white ${getStyleColor(title.style)}`}>
                            {title.style.replace('_', ' ')}
                          </div>
                        </div>
                      </div>
                      <button
                        onClick={() => copyToClipboard(title.text, 'title', index)}
                        className="ml-3 p-2 hover:bg-white/10 rounded-lg transition-colors"
                      >
                        {copiedItems[`title_${index}`] ? (
                          <Check className="w-4 h-4 text-green-400" />
                        ) : (
                          <Copy className="w-4 h-4 text-blue-400" />
                        )}
                      </button>
                    </div>
                    <div className="flex items-center gap-2">
                      <Star className="w-4 h-4 text-yellow-400" />
                      <span className="text-sm text-blue-200">
                        {title.text.length} characters
                      </span>
                    </div>
                  </motion.div>
                ))}
              </div>
            </div>

            {/* Description Section */}
            <div className="bg-white/5 rounded-xl p-6">
              <div className="flex items-center gap-3 mb-6">
                <FileText className="w-6 h-6 text-purple-400" />
                <h3 className="text-xl font-semibold text-white">Optimized Description</h3>
                <button
                  onClick={() => copyToClipboard(description, 'description', 0)}
                  className="ml-auto p-2 hover:bg-white/10 rounded-lg transition-colors"
                >
                  {copiedItems['description_0'] ? (
                    <Check className="w-4 h-4 text-green-400" />
                  ) : (
                    <Copy className="w-4 h-4 text-purple-400" />
                  )}
                </button>
              </div>
              
              <div className="bg-white/5 rounded-lg p-4">
                <pre className="text-blue-200 whitespace-pre-wrap text-sm leading-relaxed">
                  {description}
                </pre>
              </div>
              
              <div className="mt-4 flex items-center gap-4 text-sm text-blue-200">
                <span>{description.length} characters</span>
                <span>•</span>
                <span>Includes call-to-action</span>
                <span>•</span>
                <span>SEO optimized</span>
              </div>
            </div>

            {/* Tags Section */}
            <div className="bg-white/5 rounded-xl p-6">
              <div className="flex items-center gap-3 mb-6">
                <Hash className="w-6 h-6 text-green-400" />
                <h3 className="text-xl font-semibold text-white">Optimized Tags</h3>
                <span className="text-sm text-blue-200">({tags.length} tags)</span>
                <button
                  onClick={() => copyToClipboard(tags.join(', '), 'tags', 0)}
                  className="ml-auto p-2 hover:bg-white/10 rounded-lg transition-colors"
                >
                  {copiedItems['tags_0'] ? (
                    <Check className="w-4 h-4 text-green-400" />
                  ) : (
                    <Copy className="w-4 h-4 text-green-400" />
                  )}
                </button>
              </div>
              
              <div className="flex flex-wrap gap-2">
                {tags.map((tag, index) => (
                  <motion.span
                    key={index}
                    initial={{ opacity: 0, scale: 0.8 }}
                    animate={{ opacity: 1, scale: 1 }}
                    transition={{ delay: index * 0.05 }}
                    className="px-3 py-1 bg-green-500/20 text-green-200 rounded-full text-sm border border-green-500/30"
                  >
                    {tag}
                  </motion.span>
                ))}
              </div>
            </div>

            {/* Action Button */}
            <div className="text-center">
              <button
                onClick={handleComplete}
                className="px-8 py-3 bg-gradient-to-r from-purple-500 to-pink-500 hover:from-purple-600 hover:to-pink-600 text-white rounded-lg font-semibold transition-all"
              >
                Continue to Thumbnails
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default ContentOptimizer;