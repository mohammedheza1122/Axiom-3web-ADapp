import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Target, TrendingUp, BarChart3, Zap, CheckCircle, Download, RefreshCw } from 'lucide-react';

const ABTestRecommender = ({ analysisResults, onComplete }) => {
  const [abTestConfig, setAbTestConfig] = useState(null);
  const [isGenerating, setIsGenerating] = useState(false);
  const [testResults, setTestResults] = useState(null);

  useEffect(() => {
    generateABTestRecommendations();
  }, []);

  const generateABTestRecommendations = async () => {
    setIsGenerating(true);
    
    // Simulate AI analysis
    await new Promise(resolve => setTimeout(resolve, 2000));

    const config = {
      title_a: "This Secret Grew My Channel 0→100K in 6 Months!",
      title_b: "The ONE Technique That Changed Everything",
      thumbnail_a: {
        concept: "Shock Value with Bold Text",
        overlay_text: "0→100K in 6 MONTHS!",
        style: "Bold red text on bright background",
        ctr_prediction: 0.89
      },
      thumbnail_b: {
        concept: "Mystery and Intrigue",
        overlay_text: "The SECRET Nobody Knows",
        style: "Dark background with glowing text",
        ctr_prediction: 0.85
      },
      expected_ctr_gain: "12-18%",
      test_duration: "14 days",
      sample_size: "10,000 impressions",
      confidence_level: "95%",
      rationale: {
        title_strategy: "Testing shock value vs mystery hook to determine which emotional trigger resonates better with your audience",
        thumbnail_strategy: "Contrasting high-energy vs intrigue-based designs to optimize visual appeal",
        expected_outcome: "Based on your content analysis, shock value typically performs 15% better for growth-focused content"
      },
      optimization_tips: [
        "Run the test for at least 14 days to account for day-of-week variations",
        "Ensure equal distribution of impressions between variants",
        "Monitor both CTR and watch time to ensure quality traffic",
        "Consider your audience demographics when interpreting results",
        "Document learnings for future video optimization"
      ],
      metrics_to_track: [
        "Click-through rate (CTR)",
        "Average view duration",
        "Subscriber conversion rate",
        "Engagement rate (likes, comments, shares)",
        "Retention rate at 30 seconds"
      ]
    };

    setAbTestConfig(config);
    setIsGenerating(false);
  };

  const simulateTestResults = () => {
    const results = {
      variant_a: {
        impressions: 5000,
        clicks: 445,
        ctr: 0.089,
        avg_duration: 245,
        subscribers: 23,
        engagement_rate: 0.067
      },
      variant_b: {
        impressions: 5000,
        clicks: 425,
        ctr: 0.085,
        avg_duration: 238,
        subscribers: 19,
        engagement_rate: 0.063
      },
      winner: "A",
      improvement: 4.7,
      confidence: 0.92,
      recommendation: "Variant A (Shock Value) is the clear winner with 4.7% higher CTR and better engagement metrics"
    };

    setTestResults(results);
  };

  const exportResults = () => {
    const exportData = {
      ab_test_config: abTestConfig,
      test_results: testResults,
      analysis_results: analysisResults,
      export_timestamp: new Date().toISOString(),
      recommendations: {
        winning_title: abTestConfig.title_a,
        winning_thumbnail: abTestConfig.thumbnail_a,
        next_steps: [
          "Implement winning variant as default",
          "Test winning variant against new concepts",
          "Apply learnings to future video thumbnails",
          "Document successful patterns for team use"
        ]
      }
    };

    const dataStr = JSON.stringify(exportData, null, 2);
    const dataBlob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(dataBlob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'video-optimization-results.json';
    link.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div className="max-w-6xl mx-auto">
      <div className="bg-white/10 backdrop-blur-lg rounded-2xl p-8 border border-white/20">
        <h2 className="text-3xl font-bold text-white mb-6 text-center">
          A/B Test Strategy
        </h2>
        
        <p className="text-blue-200 text-center mb-8 max-w-3xl mx-auto">
          AI-recommended A/B test configuration optimized for your content and audience. 
          Run this test to maximize your video's performance.
        </p>

        {isGenerating ? (
          <div className="text-center py-12">
            <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-purple-400 mb-4"></div>
            <p className="text-blue-200 text-lg">Generating A/B test strategy...</p>
          </div>
        ) : abTestConfig && (
          <div className="space-y-8">
            {/* Test Configuration */}
            <div className="bg-white/5 rounded-xl p-6">
              <div className="flex items-center gap-3 mb-6">
                <Target className="w-6 h-6 text-blue-400" />
                <h3 className="text-xl font-semibold text-white">Test Configuration</h3>
              </div>

              <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
                {/* Variant A */}
                <div className="space-y-4">
                  <div className="text-center">
                    <h4 className="text-lg font-semibold text-white mb-2">Variant A</h4>
                    <div className="w-full h-2 bg-blue-500 rounded-full"></div>
                  </div>
                  
                  <div className="bg-white/5 rounded-lg p-4">
                    <h5 className="text-white font-medium mb-2">Title:</h5>
                    <p className="text-blue-200 text-sm mb-4">{abTestConfig.title_a}</p>
                    
                    <h5 className="text-white font-medium mb-2">Thumbnail:</h5>
                    <div className="bg-gradient-to-br from-red-500 to-yellow-500 rounded-lg p-4 text-center text-white">
                      <div className="text-lg font-bold">{abTestConfig.thumbnail_a.overlay_text}</div>
                      <div className="text-sm opacity-80">{abTestConfig.thumbnail_a.style}</div>
                    </div>
                    <div className="mt-2 text-sm text-blue-200">
                      Predicted CTR: {Math.round(abTestConfig.thumbnail_a.ctr_prediction * 100)}%
                    </div>
                  </div>
                </div>

                {/* Variant B */}
                <div className="space-y-4">
                  <div className="text-center">
                    <h4 className="text-lg font-semibold text-white mb-2">Variant B</h4>
                    <div className="w-full h-2 bg-purple-500 rounded-full"></div>
                  </div>
                  
                  <div className="bg-white/5 rounded-lg p-4">
                    <h5 className="text-white font-medium mb-2">Title:</h5>
                    <p className="text-blue-200 text-sm mb-4">{abTestConfig.title_b}</p>
                    
                    <h5 className="text-white font-medium mb-2">Thumbnail:</h5>
                    <div className="bg-gradient-to-br from-purple-900 to-blue-500 rounded-lg p-4 text-center text-white">
                      <div className="text-lg font-bold">{abTestConfig.thumbnail_b.overlay_text}</div>
                      <div className="text-sm opacity-80">{abTestConfig.thumbnail_b.style}</div>
                    </div>
                    <div className="mt-2 text-sm text-blue-200">
                      Predicted CTR: {Math.round(abTestConfig.thumbnail_b.ctr_prediction * 100)}%
                    </div>
                  </div>
                </div>
              </div>
            </div>

            {/* Test Parameters */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
              <div className="bg-white/5 rounded-lg p-4 text-center">
                <TrendingUp className="w-8 h-8 text-green-400 mx-auto mb-2" />
                <div className="text-2xl font-bold text-white">{abTestConfig.expected_ctr_gain}</div>
                <div className="text-blue-200 text-sm">Expected CTR Gain</div>
              </div>
              
              <div className="bg-white/5 rounded-lg p-4 text-center">
                <BarChart3 className="w-8 h-8 text-blue-400 mx-auto mb-2" />
                <div className="text-2xl font-bold text-white">{abTestConfig.test_duration}</div>
                <div className="text-blue-200 text-sm">Test Duration</div>
              </div>
              
              <div className="bg-white/5 rounded-lg p-4 text-center">
                <Zap className="w-8 h-8 text-yellow-400 mx-auto mb-2" />
                <div className="text-2xl font-bold text-white">{abTestConfig.sample_size}</div>
                <div className="text-blue-200 text-sm">Sample Size</div>
              </div>
              
              <div className="bg-white/5 rounded-lg p-4 text-center">
                <CheckCircle className="w-8 h-8 text-purple-400 mx-auto mb-2" />
                <div className="text-2xl font-bold text-white">{abTestConfig.confidence_level}</div>
                <div className="text-blue-200 text-sm">Confidence Level</div>
              </div>
            </div>

            {/* Rationale */}
            <div className="bg-white/5 rounded-xl p-6">
              <h3 className="text-lg font-semibold text-white mb-4">AI Rationale</h3>
              <div className="space-y-4">
                <div>
                  <h4 className="text-white font-medium mb-2">Title Strategy:</h4>
                  <p className="text-blue-200 text-sm">{abTestConfig.rationale.title_strategy}</p>
                </div>
                <div>
                  <h4 className="text-white font-medium mb-2">Thumbnail Strategy:</h4>
                  <p className="text-blue-200 text-sm">{abTestConfig.rationale.thumbnail_strategy}</p>
                </div>
                <div>
                  <h4 className="text-white font-medium mb-2">Expected Outcome:</h4>
                  <p className="text-blue-200 text-sm">{abTestConfig.rationale.expected_outcome}</p>
                </div>
              </div>
            </div>

            {/* Test Results Simulation */}
            {!testResults ? (
              <div className="text-center">
                <button
                  onClick={simulateTestResults}
                  className="px-8 py-3 bg-gradient-to-r from-green-500 to-blue-500 hover:from-green-600 hover:to-blue-600 text-white rounded-lg font-semibold transition-all"
                >
                  <RefreshCw className="w-5 h-5 inline mr-2" />
                  Simulate Test Results
                </button>
              </div>
            ) : (
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                className="bg-white/5 rounded-xl p-6"
              >
                <h3 className="text-lg font-semibold text-white mb-6">Simulated Test Results</h3>
                
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
                  <div className="space-y-4">
                    <h4 className="text-white font-medium">Variant A Results</h4>
                    <div className="space-y-2">
                      <div className="flex justify-between">
                        <span className="text-blue-200">Impressions:</span>
                        <span className="text-white">{testResults.variant_a.impressions.toLocaleString()}</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-blue-200">Clicks:</span>
                        <span className="text-white">{testResults.variant_a.clicks}</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-blue-200">CTR:</span>
                        <span className="text-white">{(testResults.variant_a.ctr * 100).toFixed(1)}%</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-blue-200">Avg Duration:</span>
                        <span className="text-white">{testResults.variant_a.avg_duration}s</span>
                      </div>
                    </div>
                  </div>
                  
                  <div className="space-y-4">
                    <h4 className="text-white font-medium">Variant B Results</h4>
                    <div className="space-y-2">
                      <div className="flex justify-between">
                        <span className="text-blue-200">Impressions:</span>
                        <span className="text-white">{testResults.variant_b.impressions.toLocaleString()}</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-blue-200">Clicks:</span>
                        <span className="text-white">{testResults.variant_b.clicks}</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-blue-200">CTR:</span>
                        <span className="text-white">{(testResults.variant_b.ctr * 100).toFixed(1)}%</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-blue-200">Avg Duration:</span>
                        <span className="text-white">{testResults.variant_b.avg_duration}s</span>
                      </div>
                    </div>
                  </div>
                </div>

                <div className="bg-green-500/20 border border-green-500/50 rounded-lg p-4">
                  <h4 className="text-green-400 font-semibold mb-2">Winner: Variant {testResults.winner}</h4>
                  <p className="text-green-200 text-sm">
                    {testResults.recommendation} ({testResults.improvement}% improvement)
                  </p>
                </div>
              </motion.div>
            )}

            {/* Action Buttons */}
            <div className="flex justify-center gap-4">
              <button
                onClick={exportResults}
                className="px-6 py-3 bg-blue-500 hover:bg-blue-600 text-white rounded-lg font-semibold transition-colors flex items-center gap-2"
              >
                <Download className="w-5 h-5" />
                Export Results
              </button>
              <button
                onClick={onComplete}
                className="px-8 py-3 bg-gradient-to-r from-purple-500 to-pink-500 hover:from-purple-600 hover:to-pink-600 text-white rounded-lg font-semibold transition-all"
              >
                Start New Analysis
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default ABTestRecommender;