#!/usr/bin/env python3
"""
Rarity Calculator - Advanced rarity analysis and reporting for Lucky Cat Syndicate collection.
"""

import json
import csv
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, asdict
from collections import Counter, defaultdict
import pandas as pd
import logging

from generator import TraitCombination

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class TraitRarity:
    """Rarity information for a single trait."""
    trait_type: str
    trait_name: str
    count: int
    percentage: float
    rarity_tier: str
    weight: int


@dataclass
class NFTRarity:
    """Complete rarity information for a single NFT."""
    token_id: int
    traits: Dict[str, str]
    rarity_score: float
    rank: int
    rarity_tier: str
    trait_rarities: List[TraitRarity]


@dataclass
class CollectionRarity:
    """Overall collection rarity statistics."""
    total_supply: int
    trait_counts: Dict[str, Dict[str, int]]
    trait_percentages: Dict[str, Dict[str, float]]
    rarity_tiers: Dict[str, Dict[str, List[int]]]
    average_rarity_score: float
    most_common_traits: List[Tuple[str, str, int]]
    rarest_traits: List[Tuple[str, str, int]]


class RarityCalculator:
    """Calculates and analyzes NFT collection rarity."""
    
    def __init__(self, config_dir: Path, output_dir: Path):
        self.config_dir = config_dir
        self.output_dir = output_dir
        
        # Load configurations
        self.traits_config = self._load_json("traits.json")
        self.rules_config = self._load_json("rules.json")
        self.collection_config = self._load_json("collection.json")
        
        # Rarity tiers configuration
        self.rarity_tiers = self.rules_config.get("rarity_tiers", {
            "common": {"min_percent": 0, "max_percent": 50},
            "uncommon": {"min_percent": 50, "max_percent": 80},
            "rare": {"min_percent": 80, "max_percent": 95},
            "epic": {"min_percent": 95, "max_percent": 99},
            "legendary": {"min_percent": 99, "max_percent": 100}
        })
    
    def _load_json(self, filename: str) -> Dict:
        """Load JSON configuration file."""
        file_path = self.config_dir / filename
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"Configuration file not found: {file_path}")
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in {filename}: {e}")
    
    def _get_rarity_tier(self, percentage: float) -> str:
        """Determine rarity tier based on percentage."""
        for tier, ranges in self.rarity_tiers.items():
            if ranges["min_percent"] <= percentage < ranges["max_percent"]:
                return tier
        return "legendary"  # Default for edge cases
    
    def _calculate_trait_rarity(self, combinations: List[TraitCombination]) -> Dict[str, Dict[str, TraitRarity]]:
        """Calculate rarity for each trait across the collection."""
        trait_counts = defaultdict(lambda: defaultdict(int))
        
        # Count occurrences of each trait
        for combination in combinations:
            for trait_type, trait_name in combination.traits.items():
                trait_counts[trait_type][trait_name] += 1
        
        total_supply = len(combinations)
        trait_rarities = {}
        
        # Calculate rarity for each trait
        for trait_type, traits in trait_counts.items():
            trait_rarities[trait_type] = {}
            
            # Get trait weight from config
            trait_weights = {}
            if trait_type in self.traits_config:
                for trait_config in self.traits_config[trait_type]:
                    trait_weights[trait_config["name"]] = trait_config["weight"]
            
            for trait_name, count in traits.items():
                percentage = (count / total_supply) * 100
                rarity_tier = self._get_rarity_tier(percentage)
                weight = trait_weights.get(trait_name, 1)
                
                trait_rarity = TraitRarity(
                    trait_type=trait_type,
                    trait_name=trait_name,
                    count=count,
                    percentage=percentage,
                    rarity_tier=rarity_tier,
                    weight=weight
                )
                
                trait_rarities[trait_type][trait_name] = trait_rarity
        
        return trait_rarities
    
    def _calculate_nft_rarity(self, combination: TraitCombination, 
                            trait_rarities: Dict[str, Dict[str, TraitRarity]]) -> NFTRarity:
        """Calculate rarity score for a single NFT."""
        trait_rarity_list = []
        total_rarity_score = 0.0
        
        for trait_type, trait_name in combination.traits.items():
            if trait_type in trait_rarities and trait_name in trait_rarities[trait_type]:
                trait_rarity = trait_rarities[trait_type][trait_name]
                trait_rarity_list.append(trait_rarity)
                # Rarity score is inverse of percentage (rarer = higher score)
                total_rarity_score += (100.0 - trait_rarity.percentage)
        
        # Average rarity score
        average_score = total_rarity_score / len(trait_rarity_list) if trait_rarity_list else 0
        
        return NFTRarity(
            token_id=combination.token_id,
            traits=combination.traits,
            rarity_score=average_score,
            rank=0,  # Will be calculated after all NFTs are processed
            rarity_tier="",  # Will be calculated after ranking
            trait_rarities=trait_rarity_list
        )
    
    def calculate_collection_rarity(self, combinations: List[TraitCombination]) -> CollectionRarity:
        """Calculate complete rarity analysis for the collection."""
        logger.info(f"Calculating rarity for {len(combinations)} NFTs...")
        
        # Calculate trait rarities
        trait_rarities = self._calculate_trait_rarity(combinations)
        
        # Calculate individual NFT rarities
        nft_rarities = []
        for combination in combinations:
            nft_rarity = self._calculate_nft_rarity(combination, trait_rarities)
            nft_rarities.append(nft_rarity)
        
        # Sort by rarity score (higher = rarer) and assign ranks
        nft_rarities.sort(key=lambda x: x.rarity_score, reverse=True)
        for i, nft_rarity in enumerate(nft_rarities):
            nft_rarity.rank = i + 1
            # Assign rarity tier based on rank percentile
            percentile = (i / len(nft_rarities)) * 100
            nft_rarity.rarity_tier = self._get_rarity_tier(100 - percentile)
        
        # Calculate collection statistics
        trait_counts = {}
        trait_percentages = {}
        
        for trait_type, traits in trait_rarities.items():
            trait_counts[trait_type] = {}
            trait_percentages[trait_type] = {}
            
            for trait_name, trait_rarity in traits.items():
                trait_counts[trait_type][trait_name] = trait_rarity.count
                trait_percentages[trait_type][trait_name] = trait_rarity.percentage
        
        # Group NFTs by rarity tier
        rarity_tier_groups = defaultdict(list)
        for nft_rarity in nft_rarities:
            rarity_tier_groups[nft_rarity.rarity_tier].append(nft_rarity.token_id)
        
        # Find most common and rarest traits
        all_traits = []
        for trait_type, traits in trait_rarities.items():
            for trait_name, trait_rarity in traits.items():
                all_traits.append((trait_type, trait_name, trait_rarity.count))
        
        most_common = sorted(all_traits, key=lambda x: x[2], reverse=True)[:10]
        rarest_traits = sorted(all_traits, key=lambda x: x[2])[:10]
        
        # Calculate average rarity score
        avg_score = sum(nft.rarity_score for nft in nft_rarities) / len(nft_rarities) if nft_rarities else 0
        
        return CollectionRarity(
            total_supply=len(combinations),
            trait_counts=trait_counts,
            trait_percentages=trait_percentages,
            rarity_tiers=dict(rarity_tier_groups),
            average_rarity_score=avg_score,
            most_common_traits=most_common,
            rarest_traits=rarest_traits
        )
    
    def generate_csv_report(self, collection_rarity: CollectionRarity, 
                          nft_rarities: List[NFTRarity]) -> Path:
        """Generate detailed CSV rarity report."""
        reports_dir = self.output_dir / "reports"
        reports_dir.mkdir(parents=True, exist_ok=True)
        
        csv_path = reports_dir / "rarity_report.csv"
        
        with open(csv_path, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            
            # Write header
            header = [
                "Token ID", "Rank", "Rarity Score", "Rarity Tier",
                "Background", "Base", "Fur", "Eyes", "Mouth", 
                "Collars", "Outfits", "Headgear", "Props", "Effects"
            ]
            writer.writerow(header)
            
            # Write NFT data
            for nft_rarity in sorted(nft_rarities, key=lambda x: x.token_id):
                row = [
                    nft_rarity.token_id,
                    nft_rarity.rank,
                    round(nft_rarity.rarity_score, 2),
                    nft_rarity.rarity_tier
                ]
                
                # Add trait values in consistent order
                trait_order = ["backgrounds", "base", "fur", "eyes", "mouth", 
                              "collars", "outfits", "headgear", "props", "effects"]
                
                for trait_type in trait_order:
                    row.append(nft_rarity.traits.get(trait_type, ""))
                
                writer.writerow(row)
        
        logger.info(f"Generated CSV rarity report: {csv_path}")
        return csv_path
    
    def generate_json_report(self, collection_rarity: CollectionRarity, 
                           nft_rarities: List[NFTRarity]) -> Path:
        """Generate detailed JSON rarity report."""
        reports_dir = self.output_dir / "reports"
        reports_dir.mkdir(parents=True, exist_ok=True)
        
        json_path = reports_dir / "rarity_report.json"
        
        # Prepare report data
        report_data = {
            "collection_stats": {
                "total_supply": collection_rarity.total_supply,
                "average_rarity_score": round(collection_rarity.average_rarity_score, 2),
                "rarity_tier_distribution": {
                    tier: len(tokens) for tier, tokens in collection_rarity.rarity_tiers.items()
                }
            },
            "trait_rarity": {},
            "nft_rarities": [],
            "most_common_traits": [
                {"trait_type": t[0], "trait_name": t[1], "count": t[2]}
                for t in collection_rarity.most_common_traits
            ],
            "rarest_traits": [
                {"trait_type": t[0], "trait_name": t[1], "count": t[2]}
                for t in collection_rarity.rarest_traits
            ]
        }
        
        # Add trait rarity data
        for trait_type, traits in collection_rarity.trait_percentages.items():
            report_data["trait_rarity"][trait_type] = {}
            for trait_name, percentage in traits.items():
                count = collection_rarity.trait_counts[trait_type][trait_name]
                rarity_tier = self._get_rarity_tier(percentage)
                
                report_data["trait_rarity"][trait_type][trait_name] = {
                    "count": count,
                    "percentage": round(percentage, 2),
                    "rarity_tier": rarity_tier
                }
        
        # Add NFT rarity data
        for nft_rarity in sorted(nft_rarities, key=lambda x: x.rank):
            nft_data = {
                "token_id": nft_rarity.token_id,
                "rank": nft_rarity.rank,
                "rarity_score": round(nft_rarity.rarity_score, 2),
                "rarity_tier": nft_rarity.rarity_tier,
                "traits": nft_rarity.traits
            }
            report_data["nft_rarities"].append(nft_data)
        
        # Save JSON report
        with open(json_path, 'w') as f:
            json.dump(report_data, f, indent=2)
        
        logger.info(f"Generated JSON rarity report: {json_path}")
        return json_path
    
    def generate_summary_report(self, collection_rarity: CollectionRarity) -> Path:
        """Generate human-readable summary report."""
        reports_dir = self.output_dir / "reports"
        reports_dir.mkdir(parents=True, exist_ok=True)
        
        summary_path = reports_dir / "rarity_summary.txt"
        
        with open(summary_path, 'w') as f:
            f.write("Lucky Cat Syndicate - Rarity Analysis Summary\n")
            f.write("=" * 50 + "\n\n")
            
            f.write(f"Collection Size: {collection_rarity.total_supply} NFTs\n")
            f.write(f"Average Rarity Score: {collection_rarity.average_rarity_score:.2f}\n\n")
            
            f.write("Rarity Tier Distribution:\n")
            for tier, tokens in sorted(collection_rarity.rarity_tiers.items()):
                percentage = (len(tokens) / collection_rarity.total_supply) * 100
                f.write(f"  {tier.capitalize()}: {len(tokens)} ({percentage:.1f}%)\n")
            
            f.write("\nMost Common Traits:\n")
            for i, (trait_type, trait_name, count) in enumerate(collection_rarity.most_common_traits[:5], 1):
                percentage = (count / collection_rarity.total_supply) * 100
                f.write(f"  {i}. {trait_type}: {trait_name} ({count} - {percentage:.1f}%)\n")
            
            f.write("\nRarest Traits:\n")
            for i, (trait_type, trait_name, count) in enumerate(collection_rarity.rarest_traits[:5], 1):
                percentage = (count / collection_rarity.total_supply) * 100
                f.write(f"  {i}. {trait_type}: {trait_name} ({count} - {percentage:.1f}%)\n")
        
        logger.info(f"Generated summary report: {summary_path}")
        return summary_path
    
    def generate_all_reports(self, combinations: List[TraitCombination]) -> Tuple[Path, Path, Path]:
        """Generate all rarity reports."""
        # Calculate collection rarity
        collection_rarity = self.calculate_collection_rarity(combinations)
        
        # Calculate individual NFT rarities
        trait_rarities = self._calculate_trait_rarity(combinations)
        nft_rarities = []
        for combination in combinations:
            nft_rarity = self._calculate_nft_rarity(combination, trait_rarities)
            nft_rarities.append(nft_rarity)
        
        # Sort by rarity score and assign ranks
        nft_rarities.sort(key=lambda x: x.rarity_score, reverse=True)
        for i, nft_rarity in enumerate(nft_rarities):
            nft_rarity.rank = i + 1
            percentile = (i / len(nft_rarities)) * 100
            nft_rarity.rarity_tier = self._get_rarity_tier(100 - percentile)
        
        # Generate reports
        csv_report = self.generate_csv_report(collection_rarity, nft_rarities)
        json_report = self.generate_json_report(collection_rarity, nft_rarities)
        summary_report = self.generate_summary_report(collection_rarity)
        
        return csv_report, json_report, summary_report
    
    def check_duplicates(self, combinations: List[TraitCombination]) -> bool:
        """Check for duplicate trait combinations."""
        trait_combinations = set()
        duplicates = []
        
        for combination in combinations:
            trait_string = json.dumps(combination.traits, sort_keys=True)
            
            if trait_string in trait_combinations:
                duplicates.append(combination.token_id)
            else:
                trait_combinations.add(trait_string)
        
        if duplicates:
            logger.error(f"Found duplicate combinations for tokens: {duplicates}")
            return False
        
        logger.info("No duplicate combinations found")
        return True


if __name__ == "__main__":
    # Example usage
    from generator import NFTGenerator, TraitCombination
    
    config_dir = Path("config")
    output_dir = Path("output")
    
    calculator = RarityCalculator(config_dir, output_dir)
    
    # Example with dummy data
    example_combinations = [
        TraitCombination(1, {"fur": "White", "eyes": "Normal Eyes"}, "hash1", 50.0),
        TraitCombination(2, {"fur": "Black", "eyes": "Happy Eyes"}, "hash2", 30.0),
    ]
    
    csv_path, json_path, summary_path = calculator.generate_all_reports(example_combinations)
    print(f"Generated reports: {csv_path}, {json_path}, {summary_path}")
