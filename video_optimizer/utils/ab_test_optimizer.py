"""
A/B Testing Optimization Module
==============================

Provides A/B testing recommendations and statistical analysis
for video content optimization experiments.
"""

import logging
from typing import Dict, List, Tuple, Any, Optional
import numpy as np
from scipy import stats
import json
from datetime import datetime, timedelta
import random

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ABTestOptimizer:
    """
    A/B testing system for video content optimization.
    Provides recommendations for testing titles, thumbnails, and content variations.
    """
    
    def __init__(self):
        """Initialize the A/B test optimizer."""
        self.test_history = []
        self.confidence_level = 0.95
        self.minimum_sample_size = 100
    
    def create_ab_test_plan(self, optimization_results: Dict[str, Any],
                           test_type: str = 'title_thumbnail') -> Dict[str, Any]:
        """
        Create a comprehensive A/B test plan.
        
        Args:
            optimization_results: Results from ContentOptimizer
            test_type: Type of test ('title', 'thumbnail', 'title_thumbnail', 'description')
            
        Returns:
            Complete A/B test plan with recommendations
        """
        logger.info(f"Creating A/B test plan for: {test_type}")
        
        titles = optimization_results.get('titles', [])
        thumbnails = optimization_results.get('thumbnails', [])
        
        if test_type == 'title':
            return self._create_title_test(titles)
        elif test_type == 'thumbnail':
            return self._create_thumbnail_test(thumbnails)
        elif test_type == 'title_thumbnail':
            return self._create_combined_test(titles, thumbnails)
        elif test_type == 'description':
            return self._create_description_test(optimization_results.get('description', ''))
        else:
            raise ValueError(f"Unsupported test type: {test_type}")
    
    def _create_title_test(self, titles: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Create A/B test plan for titles."""
        if len(titles) < 2:
            return {'error': 'Need at least 2 titles for A/B testing'}
        
        # Select contrasting titles
        title_a, title_b = self._select_contrasting_titles(titles)
        
        # Calculate expected performance
        expected_results = self._predict_title_performance(title_a, title_b)
        
        # Calculate required sample size
        sample_size = self._calculate_sample_size(
            expected_results['baseline_ctr'],
            expected_results['expected_lift'],
            power=0.8
        )
        
        test_plan = {
            'test_type': 'title_ab_test',
            'test_id': self._generate_test_id(),
            'created_at': datetime.now().isoformat(),
            'variants': {
                'variant_a': {
                    'title': title_a['text'],
                    'predicted_ctr': title_a['click_probability'],
                    'characteristics': self._analyze_title_characteristics(title_a['text'])
                },
                'variant_b': {
                    'title': title_b['text'],
                    'predicted_ctr': title_b['click_probability'],
                    'characteristics': self._analyze_title_characteristics(title_b['text'])
                }
            },
            'test_setup': {
                'traffic_split': '50/50',
                'minimum_sample_size': sample_size,
                'recommended_duration_days': self._calculate_test_duration(sample_size),
                'primary_metric': 'click_through_rate',
                'secondary_metrics': ['watch_time', 'engagement_rate', 'subscriber_conversion']
            },
            'expected_results': expected_results,
            'success_criteria': {
                'minimum_confidence': '95%',
                'minimum_effect_size': '5%',
                'statistical_power': '80%'
            },
            'recommendations': self._get_title_test_recommendations(title_a, title_b)
        }
        
        return test_plan
    
    def _create_thumbnail_test(self, thumbnails: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Create A/B test plan for thumbnails."""
        if len(thumbnails) < 2:
            return {'error': 'Need at least 2 thumbnail concepts for A/B testing'}
        
        thumb_a, thumb_b = thumbnails[0], thumbnails[1]
        
        # Predict performance based on thumbnail characteristics
        expected_results = self._predict_thumbnail_performance(thumb_a, thumb_b)
        
        sample_size = self._calculate_sample_size(
            expected_results['baseline_ctr'],
            expected_results['expected_lift'],
            power=0.8
        )
        
        test_plan = {
            'test_type': 'thumbnail_ab_test',
            'test_id': self._generate_test_id(),
            'created_at': datetime.now().isoformat(),
            'variants': {
                'variant_a': {
                    'concept': thumb_a['concept'],
                    'overlay_text': thumb_a['overlay_text'],
                    'style': thumb_a['style'],
                    'predicted_performance': 'baseline'
                },
                'variant_b': {
                    'concept': thumb_b['concept'],
                    'overlay_text': thumb_b['overlay_text'],
                    'style': thumb_b['style'],
                    'predicted_performance': 'test'
                }
            },
            'test_setup': {
                'traffic_split': '50/50',
                'minimum_sample_size': sample_size,
                'recommended_duration_days': self._calculate_test_duration(sample_size),
                'primary_metric': 'click_through_rate',
                'secondary_metrics': ['impression_ctr', 'watch_time', 'engagement_rate']
            },
            'expected_results': expected_results,
            'thumbnail_guidelines': self._get_thumbnail_guidelines(),
            'recommendations': self._get_thumbnail_test_recommendations(thumb_a, thumb_b)
        }
        
        return test_plan
    
    def _create_combined_test(self, titles: List[Dict[str, Any]], 
                             thumbnails: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Create combined title + thumbnail A/B test."""
        if len(titles) < 2 or len(thumbnails) < 2:
            return {'error': 'Need at least 2 titles and 2 thumbnails for combined testing'}
        
        # Create 2x2 test matrix
        title_a, title_b = self._select_contrasting_titles(titles)
        thumb_a, thumb_b = thumbnails[0], thumbnails[1]
        
        # Calculate combined effects
        expected_results = self._predict_combined_performance(title_a, title_b, thumb_a, thumb_b)
        
        sample_size = self._calculate_sample_size(
            expected_results['baseline_ctr'],
            expected_results['expected_lift'],
            power=0.8
        )
        
        test_plan = {
            'test_type': 'combined_ab_test',
            'test_id': self._generate_test_id(),
            'created_at': datetime.now().isoformat(),
            'test_matrix': {
                'variant_aa': {
                    'title': title_a['text'],
                    'thumbnail': thumb_a['concept'],
                    'predicted_performance': 'baseline'
                },
                'variant_ab': {
                    'title': title_a['text'],
                    'thumbnail': thumb_b['concept'],
                    'predicted_performance': 'thumbnail_test'
                },
                'variant_ba': {
                    'title': title_b['text'],
                    'thumbnail': thumb_a['concept'],
                    'predicted_performance': 'title_test'
                },
                'variant_bb': {
                    'title': title_b['text'],
                    'thumbnail': thumb_b['concept'],
                    'predicted_performance': 'combined_test'
                }
            },
            'test_setup': {
                'traffic_split': '25/25/25/25',
                'minimum_sample_size': sample_size * 2,  # Higher sample size for 4-way test
                'recommended_duration_days': self._calculate_test_duration(sample_size * 2),
                'primary_metric': 'click_through_rate',
                'secondary_metrics': ['watch_time', 'engagement_rate', 'subscriber_conversion']
            },
            'expected_results': expected_results,
            'analysis_plan': self._create_analysis_plan(),
            'recommendations': self._get_combined_test_recommendations()
        }
        
        return test_plan
    
    def _create_description_test(self, base_description: str) -> Dict[str, Any]:
        """Create A/B test for video descriptions."""
        # Generate alternative description
        alt_description = self._generate_alternative_description(base_description)
        
        test_plan = {
            'test_type': 'description_ab_test',
            'test_id': self._generate_test_id(),
            'created_at': datetime.now().isoformat(),
            'variants': {
                'variant_a': {
                    'description': base_description,
                    'characteristics': self._analyze_description_characteristics(base_description),
                    'type': 'original'
                },
                'variant_b': {
                    'description': alt_description,
                    'characteristics': self._analyze_description_characteristics(alt_description),
                    'type': 'optimized'
                }
            },
            'test_setup': {
                'traffic_split': '50/50',
                'minimum_sample_size': 500,  # Higher sample size for description tests
                'recommended_duration_days': 14,
                'primary_metric': 'engagement_rate',
                'secondary_metrics': ['comment_rate', 'like_rate', 'subscriber_conversion']
            },
            'recommendations': [
                'Monitor engagement metrics closely',
                'Description tests typically need longer duration',
                'Consider seasonal factors in description content'
            ]
        }
        
        return test_plan
    
    def analyze_test_results(self, test_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze A/B test results and provide statistical significance.
        
        Args:
            test_data: Dictionary containing test results data
            
        Returns:
            Statistical analysis of test results
        """
        test_type = test_data.get('test_type', 'unknown')
        variants = test_data.get('results', {})
        
        if len(variants) < 2:
            return {'error': 'Need at least 2 variants to analyze'}
        
        analysis = {
            'test_id': test_data.get('test_id'),
            'test_type': test_type,
            'analysis_date': datetime.now().isoformat(),
            'statistical_results': {},
            'recommendations': [],
            'winner': None,
            'confidence_level': None
        }
        
        # Perform statistical analysis based on test type
        if test_type in ['title_ab_test', 'thumbnail_ab_test']:
            analysis.update(self._analyze_two_variant_test(variants))
        elif test_type == 'combined_ab_test':
            analysis.update(self._analyze_multi_variant_test(variants))
        
        # Generate recommendations
        analysis['recommendations'] = self._generate_test_recommendations(analysis)
        
        return analysis
    
    def _analyze_two_variant_test(self, variants: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze two-variant A/B test."""
        variant_a = variants.get('variant_a', {})
        variant_b = variants.get('variant_b', {})
        
        # Extract metrics
        impressions_a = variant_a.get('impressions', 0)
        clicks_a = variant_a.get('clicks', 0)
        impressions_b = variant_b.get('impressions', 0)
        clicks_b = variant_b.get('clicks', 0)
        
        if impressions_a == 0 or impressions_b == 0:
            return {'error': 'Insufficient data for analysis'}
        
        # Calculate CTRs
        ctr_a = clicks_a / impressions_a
        ctr_b = clicks_b / impressions_b
        
        # Perform chi-square test
        chi2_stat, p_value = self._chi_square_test(
            clicks_a, impressions_a, clicks_b, impressions_b
        )
        
        # Calculate confidence interval
        ci_lower, ci_upper = self._calculate_confidence_interval(
            ctr_a, ctr_b, impressions_a, impressions_b
        )
        
        # Determine winner
        is_significant = p_value < (1 - self.confidence_level)
        winner = 'variant_b' if ctr_b > ctr_a and is_significant else 'variant_a' if is_significant else 'no_winner'
        
        # Calculate lift
        lift = ((ctr_b - ctr_a) / ctr_a) * 100 if ctr_a > 0 else 0
        
        return {
            'statistical_results': {
                'variant_a_ctr': ctr_a,
                'variant_b_ctr': ctr_b,
                'lift_percentage': lift,
                'p_value': p_value,
                'chi_square_stat': chi2_stat,
                'is_significant': is_significant,
                'confidence_interval': {
                    'lower': ci_lower,
                    'upper': ci_upper
                }
            },
            'winner': winner,
            'confidence_level': f"{self.confidence_level * 100}%"
        }
    
    def _analyze_multi_variant_test(self, variants: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze multi-variant test (e.g., 2x2 factorial)."""
        results = {}
        
        # Extract all variant data
        variant_data = []
        for variant_name, data in variants.items():
            impressions = data.get('impressions', 0)
            clicks = data.get('clicks', 0)
            ctr = clicks / impressions if impressions > 0 else 0
            
            variant_data.append({
                'name': variant_name,
                'impressions': impressions,
                'clicks': clicks,
                'ctr': ctr
            })
        
        # Find best performing variant
        best_variant = max(variant_data, key=lambda x: x['ctr'])
        
        # Perform pairwise comparisons with baseline (first variant)
        baseline = variant_data[0]
        comparisons = []
        
        for variant in variant_data[1:]:
            chi2_stat, p_value = self._chi_square_test(
                baseline['clicks'], baseline['impressions'],
                variant['clicks'], variant['impressions']
            )
            
            lift = ((variant['ctr'] - baseline['ctr']) / baseline['ctr']) * 100 if baseline['ctr'] > 0 else 0
            
            comparisons.append({
                'variant': variant['name'],
                'lift': lift,
                'p_value': p_value,
                'is_significant': p_value < (1 - self.confidence_level)
            })
        
        return {
            'statistical_results': {
                'variant_performance': variant_data,
                'pairwise_comparisons': comparisons,
                'best_variant': best_variant['name'],
                'best_ctr': best_variant['ctr']
            },
            'winner': best_variant['name'],
            'confidence_level': f"{self.confidence_level * 100}%"
        }
    
    def _chi_square_test(self, clicks_a: int, impressions_a: int, 
                        clicks_b: int, impressions_b: int) -> Tuple[float, float]:
        """Perform chi-square test for A/B test significance."""
        # Create contingency table
        observed = np.array([
            [clicks_a, impressions_a - clicks_a],
            [clicks_b, impressions_b - clicks_b]
        ])
        
        chi2_stat, p_value, _, _ = stats.chi2_contingency(observed)
        return chi2_stat, p_value
    
    def _calculate_confidence_interval(self, ctr_a: float, ctr_b: float,
                                     n_a: int, n_b: int) -> Tuple[float, float]:
        """Calculate confidence interval for the difference in CTRs."""
        # Standard error of the difference
        se_diff = np.sqrt((ctr_a * (1 - ctr_a) / n_a) + (ctr_b * (1 - ctr_b) / n_b))
        
        # Difference in CTRs
        diff = ctr_b - ctr_a
        
        # Z-score for 95% confidence
        z_score = 1.96
        
        # Confidence interval
        ci_lower = diff - (z_score * se_diff)
        ci_upper = diff + (z_score * se_diff)
        
        return ci_lower, ci_upper
    
    def _calculate_sample_size(self, baseline_ctr: float, expected_lift: float, 
                              power: float = 0.8, alpha: float = 0.05) -> int:
        """Calculate required sample size for A/B test."""
        # Convert lift to absolute difference
        effect_size = baseline_ctr * expected_lift
        
        # Calculate sample size using power analysis
        # This is a simplified calculation
        z_alpha = stats.norm.ppf(1 - alpha/2)
        z_beta = stats.norm.ppf(power)
        
        p1 = baseline_ctr
        p2 = baseline_ctr + effect_size
        p_pooled = (p1 + p2) / 2
        
        numerator = (z_alpha * np.sqrt(2 * p_pooled * (1 - p_pooled)) + 
                    z_beta * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
        denominator = (p2 - p1) ** 2
        
        sample_size = int(np.ceil(numerator / denominator))
        
        # Ensure minimum sample size
        return max(sample_size, self.minimum_sample_size)
    
    def _calculate_test_duration(self, sample_size: int, daily_traffic: int = 1000) -> int:
        """Calculate recommended test duration in days."""
        # Estimate based on expected daily traffic
        duration_days = np.ceil(sample_size / daily_traffic)
        
        # Minimum 3 days, maximum 30 days
        return max(3, min(30, int(duration_days)))
    
    def _select_contrasting_titles(self, titles: List[Dict[str, Any]]) -> Tuple[Dict[str, Any], Dict[str, Any]]:
        """Select two contrasting titles for A/B testing."""
        if len(titles) < 2:
            return titles[0], titles[0]
        
        # Sort by click probability
        sorted_titles = sorted(titles, key=lambda x: x['click_probability'], reverse=True)
        
        # Select highest scoring title as variant A
        title_a = sorted_titles[0]
        
        # Find most contrasting title for variant B
        title_b = self._find_most_contrasting_title(title_a, sorted_titles[1:])
        
        return title_a, title_b
    
    def _find_most_contrasting_title(self, reference_title: Dict[str, Any], 
                                   candidates: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Find the most contrasting title based on characteristics."""
        ref_text = reference_title['text'].lower()
        ref_chars = self._analyze_title_characteristics(reference_title['text'])
        
        best_contrast = candidates[0]
        max_differences = 0
        
        for candidate in candidates:
            cand_chars = self._analyze_title_characteristics(candidate['text'])
            
            # Count differences in characteristics
            differences = sum([
                ref_chars['has_question'] != cand_chars['has_question'],
                ref_chars['has_number'] != cand_chars['has_number'],
                ref_chars['has_emotional_words'] != cand_chars['has_emotional_words'],
                ref_chars['has_caps'] != cand_chars['has_caps'],
                abs(ref_chars['length'] - cand_chars['length']) > 10
            ])
            
            if differences > max_differences:
                max_differences = differences
                best_contrast = candidate
        
        return best_contrast
    
    def _analyze_title_characteristics(self, title: str) -> Dict[str, Any]:
        """Analyze title characteristics for A/B testing."""
        import re
        
        return {
            'length': len(title),
            'word_count': len(title.split()),
            'has_question': '?' in title,
            'has_exclamation': '!' in title,
            'has_number': bool(re.search(r'\d+', title)),
            'has_caps': any(word.isupper() for word in title.split()),
            'has_emotional_words': any(word in title.lower() for word in 
                                     ['amazing', 'incredible', 'shocking', 'unbelievable']),
            'starts_with_number': title.strip()[0].isdigit() if title.strip() else False,
            'has_colon': ':' in title
        }
    
    def _analyze_description_characteristics(self, description: str) -> Dict[str, Any]:
        """Analyze description characteristics."""
        lines = description.split('\n')
        
        return {
            'length': len(description),
            'line_count': len(lines),
            'has_timestamps': any('0:' in line or '1:' in line for line in lines),
            'has_hashtags': '#' in description,
            'has_call_to_action': any(phrase in description.lower() for phrase in 
                                    ['subscribe', 'like', 'comment', 'follow']),
            'has_emojis': any(ord(char) > 127 for char in description),
            'paragraph_count': len([p for p in description.split('\n\n') if p.strip()])
        }
    
    def _predict_title_performance(self, title_a: Dict[str, Any], 
                                  title_b: Dict[str, Any]) -> Dict[str, Any]:
        """Predict performance difference between titles."""
        baseline_ctr = 0.05  # Assume 5% baseline CTR
        
        # Calculate expected lift based on click probability difference
        prob_diff = title_b['click_probability'] - title_a['click_probability']
        expected_lift = prob_diff * 0.2  # Convert to realistic lift percentage
        
        return {
            'baseline_ctr': baseline_ctr,
            'expected_lift': expected_lift,
            'predicted_winner': 'variant_b' if prob_diff > 0 else 'variant_a',
            'confidence': min(abs(prob_diff) * 100, 80)  # Cap at 80% confidence
        }
    
    def _predict_thumbnail_performance(self, thumb_a: Dict[str, Any], 
                                     thumb_b: Dict[str, Any]) -> Dict[str, Any]:
        """Predict performance difference between thumbnails."""
        baseline_ctr = 0.05
        
        # Score thumbnails based on characteristics
        score_a = self._score_thumbnail(thumb_a)
        score_b = self._score_thumbnail(thumb_b)
        
        expected_lift = (score_b - score_a) * 0.1  # Convert to lift percentage
        
        return {
            'baseline_ctr': baseline_ctr,
            'expected_lift': expected_lift,
            'predicted_winner': 'variant_b' if score_b > score_a else 'variant_a',
            'confidence': min(abs(score_b - score_a) * 50, 70)
        }
    
    def _predict_combined_performance(self, title_a: Dict[str, Any], title_b: Dict[str, Any],
                                    thumb_a: Dict[str, Any], thumb_b: Dict[str, Any]) -> Dict[str, Any]:
        """Predict performance for combined title+thumbnail test."""
        baseline_ctr = 0.05
        
        # Calculate individual effects
        title_effect = (title_b['click_probability'] - title_a['click_probability']) * 0.15
        thumb_effect = (self._score_thumbnail(thumb_b) - self._score_thumbnail(thumb_a)) * 0.08
        
        # Combined effect (not simply additive due to interactions)
        combined_lift = title_effect + thumb_effect + (title_effect * thumb_effect * 0.5)
        
        return {
            'baseline_ctr': baseline_ctr,
            'expected_lift': combined_lift,
            'title_contribution': title_effect,
            'thumbnail_contribution': thumb_effect,
            'interaction_effect': title_effect * thumb_effect * 0.5
        }
    
    def _score_thumbnail(self, thumbnail: Dict[str, Any]) -> float:
        """Score thumbnail based on characteristics."""
        score = 0.5  # Base score
        
        concept = thumbnail.get('concept', '').lower()
        style = thumbnail.get('style', '').lower()
        overlay_text = thumbnail.get('overlay_text', '')
        
        # Positive factors
        if 'bright' in style or 'high contrast' in style:
            score += 0.2
        if 'emotional' in concept or 'excited' in concept:
            score += 0.15
        if len(overlay_text) <= 10:  # Short, punchy text
            score += 0.1
        if 'split' in concept or 'comparison' in concept:
            score += 0.1
        
        # Negative factors
        if 'dark' in style and 'dramatic' not in concept:
            score -= 0.1
        if len(overlay_text) > 20:
            score -= 0.05
        
        return max(0, min(1, score))
    
    def _generate_alternative_description(self, base_description: str) -> str:
        """Generate an alternative description for A/B testing."""
        # This is a simplified version - in practice, you'd use more sophisticated methods
        lines = base_description.split('\n')
        
        # Modify the hook (first paragraph)
        if lines:
            first_line = lines[0]
            # Add more engaging elements
            if not any(emoji in first_line for emoji in ['🔥', '✨', '🎯', '💯']):
                lines[0] = f"🔥 {first_line}"
        
        # Add stronger call-to-action if not present
        cta_keywords = ['subscribe', 'like', 'comment', 'follow']
        has_cta = any(keyword in base_description.lower() for keyword in cta_keywords)
        
        if not has_cta:
            lines.append("\n🚀 SMASH that subscribe button for more amazing content!")
        
        return '\n'.join(lines)
    
    def _create_analysis_plan(self) -> Dict[str, Any]:
        """Create statistical analysis plan for multi-variant test."""
        return {
            'primary_analysis': 'Compare all variants to baseline using chi-square tests',
            'multiple_comparisons': 'Apply Bonferroni correction for multiple testing',
            'interaction_analysis': 'Test for interaction effects between title and thumbnail',
            'segmentation': 'Analyze results by traffic source and device type',
            'timeline': [
                'Day 3: Early peek at results (no decisions)',
                'Day 7: Interim analysis',
                'Day 14: Final analysis and decision'
            ]
        }
    
    def _get_title_test_recommendations(self, title_a: Dict[str, Any], 
                                      title_b: Dict[str, Any]) -> List[str]:
        """Get recommendations for title A/B test."""
        recommendations = [
            'Monitor click-through rate as primary metric',
            'Track watch time to ensure clicks convert to engagement',
            'Consider seasonal factors that might affect performance',
            'Run test for at least one week to account for day-of-week effects'
        ]
        
        # Add specific recommendations based on title characteristics
        chars_a = self._analyze_title_characteristics(title_a['text'])
        chars_b = self._analyze_title_characteristics(title_b['text'])
        
        if chars_a['has_question'] != chars_b['has_question']:
            recommendations.append('This test will help determine if question-based titles work for your audience')
        
        if chars_a['has_number'] != chars_b['has_number']:
            recommendations.append('Monitor if numbered titles perform better for your content type')
        
        return recommendations
    
    def _get_thumbnail_test_recommendations(self, thumb_a: Dict[str, Any], 
                                         thumb_b: Dict[str, Any]) -> List[str]:
        """Get recommendations for thumbnail A/B test."""
        return [
            'Focus on click-through rate and impression CTR',
            'Monitor performance across different devices (mobile vs desktop)',
            'Consider testing during different times of day',
            'Ensure thumbnails are clearly visible at small sizes',
            'Track if higher CTR translates to better overall video performance'
        ]
    
    def _get_combined_test_recommendations(self) -> List[str]:
        """Get recommendations for combined title+thumbnail test."""
        return [
            'This 2x2 factorial test will reveal interaction effects',
            'Requires larger sample size - plan for longer test duration',
            'Analyze main effects and interaction effects separately',
            'Consider which combination works best for your specific audience',
            'Use results to inform future content optimization strategy'
        ]
    
    def _get_thumbnail_guidelines(self) -> Dict[str, List[str]]:
        """Get thumbnail design guidelines."""
        return {
            'best_practices': [
                'Use high contrast colors',
                'Keep text large and readable',
                'Show clear facial expressions',
                'Avoid cluttered designs',
                'Test on mobile devices'
            ],
            'text_guidelines': [
                'Maximum 6 words of text',
                'Use bold, sans-serif fonts',
                'Ensure text contrasts with background',
                'Place text in upper third of image'
            ],
            'color_psychology': [
                'Red: Creates urgency and excitement',
                'Blue: Builds trust and professionalism',
                'Yellow: Grabs attention and conveys happiness',
                'Green: Suggests growth and positivity'
            ]
        }
    
    def _generate_test_recommendations(self, analysis: Dict[str, Any]) -> List[str]:
        """Generate recommendations based on test results."""
        recommendations = []
        
        winner = analysis.get('winner')
        is_significant = analysis.get('statistical_results', {}).get('is_significant', False)
        
        if winner and winner != 'no_winner' and is_significant:
            recommendations.append(f'Implement {winner} as it shows statistically significant improvement')
            recommendations.append('Monitor long-term performance to ensure sustained improvement')
        elif not is_significant:
            recommendations.append('No significant difference detected - consider testing more contrasting variants')
            recommendations.append('Extend test duration if sample size is still growing')
        
        # Add general recommendations
        recommendations.extend([
            'Document learnings for future optimization efforts',
            'Consider testing the winning variant against new alternatives',
            'Apply insights to similar content in your catalog'
        ])
        
        return recommendations
    
    def _generate_test_id(self) -> str:
        """Generate unique test ID."""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        random_suffix = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=4))
        return f"TEST_{timestamp}_{random_suffix}"