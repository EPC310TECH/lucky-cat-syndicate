#!/usr/bin/env python3
"""
NFT Generator - Core image generation logic for Lucky Cat Syndicate collection.
"""

import json
import random
import hashlib
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Set
from dataclasses import dataclass
from PIL import Image, ImageDraw
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class Trait:
    """Represents a single trait option."""
    name: str
    file: str
    weight: int
    conflicts: Optional[List[str]] = None
    required: Optional[List[str]] = None


@dataclass
class TraitCombination:
    """Represents a complete NFT trait combination."""
    token_id: int
    traits: Dict[str, str]
    image_hash: str
    rarity_score: float


class NFTGenerator:
    """Main NFT generation engine."""
    
    def __init__(self, config_dir: Path, assets_dir: Path, output_dir: Path):
        self.config_dir = config_dir
        self.assets_dir = assets_dir
        self.output_dir = output_dir
        
        # Load configurations
        self.traits_config = self._load_json("traits.json")
        self.rules_config = self._load_json("rules.json")
        self.collection_config = self._load_json("collection.json")
        
        # Initialize traits data structure
        self.traits = self._parse_traits()
        
        # Track generated combinations to prevent duplicates
        self.generated_hashes: Set[str] = set()
        
        # Canvas dimensions
        self.canvas_size = self.rules_config.get("canvas_size", {"width": 1024, "height": 1024})
        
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
    
    def _parse_traits(self) -> Dict[str, List[Trait]]:
        """Parse traits configuration into Trait objects."""
        traits = {}
        for category, trait_list in self.traits_config.items():
            traits[category] = []
            for trait_data in trait_list:
                trait = Trait(
                    name=trait_data["name"],
                    file=trait_data["file"],
                    weight=trait_data["weight"],
                    conflicts=trait_data.get("conflicts"),
                    required=trait_data.get("required")
                )
                traits[category].append(trait)
        return traits
    
    def _get_layer_order(self) -> List[str]:
        """Get the layer order from rules configuration."""
        return self.rules_config.get("layer_order", list(self.traits.keys()))
    
    def _check_conflicts(self, selected_traits: Dict[str, str]) -> bool:
        """Check if selected traits have conflicts."""
        conflicts = self.rules_config.get("conflicts", [])
        
        for conflict in conflicts:
            traits_to_check = conflict["traits"]
            for category, conflicting_traits in traits_to_check.items():
                if category in selected_traits:
                    selected_trait = selected_traits[category]
                    if selected_trait in conflicting_traits:
                        # Check if any other conflicting trait is also selected
                        for other_trait in conflicting_traits:
                            if other_trait != selected_trait and other_trait in conflicting_traits:
                                # This is a conflict if both are selected in the same category
                                # But since we only select one per category, we need to check differently
                                pass
        return True  # No conflicts found
    
    def _apply_requirements(self, selected_traits: Dict[str, str]) -> Dict[str, int]:
        """Apply requirement-based weight adjustments."""
        weight_adjustments = {}
        requirements = self.rules_config.get("requirements", [])
        
        for requirement in requirements:
            condition = requirement.get("condition", {})
            effect = requirement.get("effect", {})
            
            # Check if condition is met
            condition_met = True
            for category, required_trait in condition.items():
                if selected_traits.get(category) != required_trait:
                    condition_met = False
                    break
            
            if condition_met:
                # Apply weight bonuses
                for category, adjustments in effect.items():
                    for trait_name, bonus in adjustments.items():
                        weight_adjustments[f"{category}_{trait_name}"] = bonus.get("weight_bonus", 0)
        
        return weight_adjustments
    
    def _select_trait(self, category: str, selected_traits: Dict[str, str], 
                     weight_adjustments: Dict[str, int]) -> str:
        """Select a trait for a category based on weights and rules."""
        available_traits = []
        
        for trait in self.traits[category]:
            # Check for conflicts with already selected traits
            conflict_found = False
            if trait.conflicts:
                for conflict_category, conflict_traits in trait.conflicts.items():
                    if conflict_category in selected_traits:
                        if selected_traits[conflict_category] in conflict_traits:
                            conflict_found = True
                            break
            
            if not conflict_found:
                # Calculate adjusted weight
                base_weight = trait.weight
                adjustment_key = f"{category}_{trait.name}"
                adjusted_weight = base_weight + weight_adjustments.get(adjustment_key, 0)
                available_traits.append((trait.name, max(1, adjusted_weight)))
        
        if not available_traits:
            # Fallback to first trait if no available traits
            return self.traits[category][0].name
        
        # Weighted random selection
        trait_names, weights = zip(*available_traits)
        selected_trait = random.choices(trait_names, weights=weights)[0]
        return selected_trait
    
    def _generate_trait_combination(self, token_id: int) -> Optional[TraitCombination]:
        """Generate a single trait combination."""
        layer_order = self._get_layer_order()
        selected_traits = {}
        
        # Generate traits in order
        for category in layer_order:
            if category in self.traits:
                # Apply weight adjustments based on previously selected traits
                weight_adjustments = self._apply_requirements(selected_traits)
                trait = self._select_trait(category, selected_traits, weight_adjustments)
                selected_traits[category] = trait
        
        # Create hash for uniqueness check
        trait_string = json.dumps(selected_traits, sort_keys=True)
        image_hash = hashlib.md5(trait_string.encode()).hexdigest()
        
        # Check for duplicates
        if image_hash in self.generated_hashes:
            return None
        
        # Calculate rarity score (simplified - will be enhanced in rarity.py)
        rarity_score = self._calculate_rarity_score(selected_traits)
        
        return TraitCombination(
            token_id=token_id,
            traits=selected_traits,
            image_hash=image_hash,
            rarity_score=rarity_score
        )
    
    def _calculate_rarity_score(self, traits: Dict[str, str]) -> float:
        """Calculate a basic rarity score for trait combination."""
        total_weight = 0
        selected_weight = 0
        
        for category, trait_name in traits.items():
            if category in self.traits:
                category_traits = self.traits[category]
                category_total_weight = sum(t.weight for t in category_traits)
                
                # Find weight of selected trait
                selected_trait_weight = next(
                    (t.weight for t in category_traits if t.name == trait_name), 
                    1
                )
                
                total_weight += category_total_weight
                selected_weight += selected_trait_weight
        
        # Rarity score: lower score = rarer
        return (selected_weight / total_weight) * 100 if total_weight > 0 else 50
    
    def _compose_image(self, traits: Dict[str, str]) -> Image.Image:
        """Compose the final image from trait layers."""
        layer_order = self._get_layer_order()
        
        # Create base canvas
        canvas = Image.new(
            'RGBA', 
            (self.canvas_size["width"], self.canvas_size["height"]), 
            (0, 0, 0, 0)
        )
        
        for category in layer_order:
            if category in traits:
                trait_name = traits[category]
                
                # Find the trait file
                trait_file = None
                for trait in self.traits[category]:
                    if trait.name == trait_name and trait.file != "none.png":
                        trait_file = trait.file
                        break
                
                if trait_file:
                    layer_path = self.assets_dir / category / trait_file
                    
                    if layer_path.exists():
                        try:
                            layer = Image.open(layer_path)
                            layer = layer.convert('RGBA')
                            
                            # Resize layer to match canvas if needed
                            if layer.size != (self.canvas_size["width"], self.canvas_size["height"]):
                                layer = layer.resize(
                                    (self.canvas_size["width"], self.canvas_size["height"]),
                                    Image.Resampling.LANCZOS
                                )
                            
                            # Paste layer onto canvas
                            canvas.paste(layer, (0, 0), layer)
                            layer.close()
                            
                        except Exception as e:
                            logger.warning(f"Failed to load layer {layer_path}: {e}")
                    else:
                        logger.warning(f"Layer file not found: {layer_path}")
        
        return canvas
    
    def _save_image(self, image: Image.Image, token_id: int) -> Path:
        """Save the composed image to output directory."""
        images_dir = self.output_dir / "images"
        images_dir.mkdir(parents=True, exist_ok=True)
        
        # Format filename with padding
        padding = self.collection_config.get("padding", 3)
        filename = f"{token_id:0{padding}d}.png"
        output_path = images_dir / filename
        
        # Save with quality settings
        quality = self.collection_config.get("generator_settings", {}).get("output_format", {}).get("image_quality", 95)
        image.save(output_path, "PNG", quality=quality)
        
        return output_path
    
    def generate_collection(self) -> List[TraitCombination]:
        """Generate the entire NFT collection."""
        supply = self.collection_config.get("supply", 1000)
        generated_combinations = []
        
        logger.info(f"Starting generation of {supply} NFTs...")
        
        attempts = 0
        max_attempts = supply * 10  # Prevent infinite loops
        
        while len(generated_combinations) < supply and attempts < max_attempts:
            attempts += 1
            token_id = len(generated_combinations) + 1
            
            combination = self._generate_trait_combination(token_id)
            
            if combination:
                # Generate and save image
                image = self._compose_image(combination.traits)
                self._save_image(image, token_id)
                image.close()
                
                # Add to generated combinations
                generated_combinations.append(combination)
                self.generated_hashes.add(combination.image_hash)
                
                if len(generated_combinations) % 100 == 0:
                    logger.info(f"Generated {len(generated_combinations)}/{supply} NFTs")
        
        if len(generated_combinations) < supply:
            logger.warning(f"Only generated {len(generated_combinations)}/{supply} NFTs after {attempts} attempts")
        
        logger.info(f"Generation complete. Generated {len(generated_combinations)} unique NFTs.")
        return generated_combinations
    
    def clean_output(self):
        """Clean output directories."""
        import shutil
        
        output_dirs = ["images", "metadata", "reports"]
        for dir_name in output_dirs:
            dir_path = self.output_dir / dir_name
            if dir_path.exists():
                shutil.rmtree(dir_path)
                logger.info(f"Cleaned {dir_path}")
        
        logger.info("Output directories cleaned")


if __name__ == "__main__":
    # Example usage
    config_dir = Path("config")
    assets_dir = Path("assets")
    output_dir = Path("output")
    
    generator = NFTGenerator(config_dir, assets_dir, output_dir)
    combinations = generator.generate_collection()
    
    print(f"Generated {len(combinations)} NFTs")
