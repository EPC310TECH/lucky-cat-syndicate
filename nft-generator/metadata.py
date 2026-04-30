#!/usr/bin/env python3
"""
Metadata Generator - OpenSea-compatible JSON metadata generation for Lucky Cat Syndicate.
"""

import json
from pathlib import Path
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
import logging

from generator import TraitCombination

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class Attribute:
    """Represents an NFT attribute/trait."""
    trait_type: str
    value: str


@dataclass
class NFTMetadata:
    """Complete NFT metadata structure."""
    name: str
    description: str
    image: str
    attributes: List[Attribute]
    token_id: int
    external_url: Optional[str] = None
    background_color: Optional[str] = None
    animation_url: Optional[str] = None
    youtube_url: Optional[str] = None


class MetadataGenerator:
    """Generates OpenSea-compatible metadata for NFT collection."""
    
    def __init__(self, config_dir: Path, output_dir: Path):
        self.config_dir = config_dir
        self.output_dir = output_dir
        
        # Load collection configuration
        self.collection_config = self._load_json("collection.json")
        
        # Metadata settings
        self.base_uri = self.collection_config.get("base_uri", "ipfs://REPLACE_WITH_CID/")
        self.collection_name = self.collection_config.get("name", "Lucky Cat Syndicate")
        self.collection_description = self.collection_config.get("description", "")
        self.external_url = self.collection_config.get("external_url")
        self.padding = self.collection_config.get("padding", 3)
    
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
    
    def _format_token_id(self, token_id: int) -> str:
        """Format token ID with padding."""
        return f"{token_id:0{self.padding}d}"
    
    def _create_attributes(self, traits: Dict[str, str]) -> List[Attribute]:
        """Create attribute list from trait dictionary."""
        attributes = []
        
        # Sort traits by category name for consistency
        sorted_traits = sorted(traits.items())
        
        for category, trait_name in sorted_traits:
            # Skip "None" traits
            if trait_name.lower() != "none":
                # Capitalize category name for display
                display_category = category.capitalize().replace("_", " ")
                attribute = Attribute(
                    trait_type=display_category,
                    value=trait_name
                )
                attributes.append(attribute)
        
        # Add trait count if enabled
        if self.collection_config.get("attributes", {}).get("trait_count", False):
            trait_count = len([t for t in traits.values() if t.lower() != "none"])
            count_attribute = Attribute(
                trait_type="Trait Count",
                value=str(trait_count)
            )
            attributes.append(count_attribute)
        
        return attributes
    
    def _create_image_uri(self, token_id: int) -> str:
        """Create the image URI for the token."""
        formatted_id = self._format_token_id(token_id)
        return f"{self.base_uri}{formatted_id}.png"
    
    def create_metadata(self, combination: TraitCombination) -> NFTMetadata:
        """Create metadata for a single NFT combination."""
        formatted_id = self._format_token_id(combination.token_id)
        
        # Create attributes
        attributes = self._create_attributes(combination.traits)
        
        # Create metadata
        metadata = NFTMetadata(
            name=f"{self.collection_name} #{formatted_id}",
            description=self.collection_description,
            image=self._create_image_uri(combination.token_id),
            attributes=attributes,
            token_id=combination.token_id,
            external_url=self.external_url
        )
        
        return metadata
    
    def metadata_to_dict(self, metadata: NFTMetadata) -> Dict[str, Any]:
        """Convert metadata object to dictionary for JSON serialization."""
        data = asdict(metadata)
        
        # Convert attributes to list of dictionaries
        data["attributes"] = [
            {"trait_type": attr.trait_type, "value": attr.value}
            for attr in metadata.attributes
        ]
        
        # Remove None values
        data = {k: v for k, v in data.items() if v is not None}
        
        return data
    
    def save_metadata(self, metadata: NFTMetadata) -> Path:
        """Save metadata to JSON file."""
        metadata_dir = self.output_dir / "metadata"
        metadata_dir.mkdir(parents=True, exist_ok=True)
        
        # Format filename
        formatted_id = self._format_token_id(metadata.token_id)
        filename = f"{formatted_id}.json"
        output_path = metadata_dir / filename
        
        # Convert to dictionary and save
        metadata_dict = self.metadata_to_dict(metadata)
        
        with open(output_path, 'w') as f:
            json.dump(metadata_dict, f, indent=2)
        
        return output_path
    
    def generate_collection_metadata(self, combinations: List[TraitCombination]) -> List[Path]:
        """Generate metadata for entire collection."""
        metadata_files = []
        
        logger.info(f"Generating metadata for {len(combinations)} NFTs...")
        
        for combination in combinations:
            metadata = self.create_metadata(combination)
            metadata_path = self.save_metadata(metadata)
            metadata_files.append(metadata_path)
        
        logger.info(f"Generated {len(metadata_files)} metadata files")
        return metadata_files
    
    def update_image_uris(self, ipfs_cid: str) -> None:
        """Update image URIs after IPFS upload."""
        metadata_dir = self.output_dir / "metadata"
        
        if not metadata_dir.exists():
            raise FileNotFoundError(f"Metadata directory not found: {metadata_dir}")
        
        new_base_uri = f"ipfs://{ipfs_cid}/"
        updated_count = 0
        
        for metadata_file in metadata_dir.glob("*.json"):
            try:
                with open(metadata_file, 'r') as f:
                    metadata = json.load(f)
                
                # Update image URI
                old_uri = metadata.get("image", "")
                if old_uri.startswith("ipfs://REPLACE_WITH_CID/"):
                    filename = old_uri.split("/")[-1]
                    metadata["image"] = f"{new_base_uri}{filename}"
                    
                    # Save updated metadata
                    with open(metadata_file, 'w') as f:
                        json.dump(metadata, f, indent=2)
                    
                    updated_count += 1
            
            except Exception as e:
                logger.warning(f"Failed to update {metadata_file}: {e}")
        
        logger.info(f"Updated image URIs in {updated_count} metadata files")
    
    def generate_collection_json(self, combinations: List[TraitCombination]) -> Path:
        """Generate collection-level metadata JSON."""
        collection_data = {
            "name": self.collection_name,
            "description": self.collection_description,
            "symbol": self.collection_config.get("symbol", ""),
            "supply": len(combinations),
            "external_url": self.external_url,
            "base_uri": self.base_uri,
            "royalty": self.collection_config.get("royalty", {}),
            "attributes": {
                "display_type": self.collection_config.get("attributes", {}).get("display_type", "string"),
                "trait_count": self.collection_config.get("attributes", {}).get("trait_count", False)
            }
        }
        
        # Remove None values
        collection_data = {k: v for k, v in collection_data.items() if v is not None}
        
        # Save collection metadata
        collection_path = self.output_dir / "collection.json"
        with open(collection_path, 'w') as f:
            json.dump(collection_data, f, indent=2)
        
        logger.info(f"Generated collection metadata: {collection_path}")
        return collection_path
    
    def validate_metadata(self, combinations: List[TraitCombination]) -> bool:
        """Validate that all metadata files exist and are valid."""
        metadata_dir = self.output_dir / "metadata"
        
        if not metadata_dir.exists():
            logger.error("Metadata directory does not exist")
            return False
        
        expected_files = set()
        for combination in combinations:
            formatted_id = self._format_token_id(combination.token_id)
            expected_files.add(f"{formatted_id}.json")
        
        actual_files = set()
        for metadata_file in metadata_dir.glob("*.json"):
            actual_files.add(metadata_file.name)
        
        missing_files = expected_files - actual_files
        extra_files = actual_files - expected_files
        
        if missing_files:
            logger.error(f"Missing metadata files: {missing_files}")
            return False
        
        if extra_files:
            logger.warning(f"Extra metadata files: {extra_files}")
        
        # Validate JSON structure of each file
        for combination in combinations:
            formatted_id = self._format_token_id(combination.token_id)
            metadata_file = metadata_dir / f"{formatted_id}.json"
            
            try:
                with open(metadata_file, 'r') as f:
                    metadata = json.load(f)
                
                # Check required fields
                required_fields = ["name", "description", "image", "attributes"]
                for field in required_fields:
                    if field not in metadata:
                        logger.error(f"Missing required field '{field}' in {metadata_file}")
                        return False
                
                # Check attributes structure
                if not isinstance(metadata["attributes"], list):
                    logger.error(f"Invalid attributes format in {metadata_file}")
                    return False
                
                for attr in metadata["attributes"]:
                    if "trait_type" not in attr or "value" not in attr:
                        logger.error(f"Invalid attribute format in {metadata_file}")
                        return False
            
            except Exception as e:
                logger.error(f"Invalid JSON in {metadata_file}: {e}")
                return False
        
        logger.info("All metadata files validated successfully")
        return True


if __name__ == "__main__":
    # Example usage
    from generator import NFTGenerator, TraitCombination
    
    config_dir = Path("config")
    output_dir = Path("output")
    
    metadata_gen = MetadataGenerator(config_dir, output_dir)
    
    # Example combination
    example_combination = TraitCombination(
        token_id=1,
        traits={"backgrounds": "Tokyo Skyline", "fur": "White", "eyes": "Normal Eyes"},
        image_hash="abc123",
        rarity_score=50.0
    )
    
    metadata = metadata_gen.create_metadata(example_combination)
    print(json.dumps(metadata_gen.metadata_to_dict(metadata), indent=2))
