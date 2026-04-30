#!/usr/bin/env python3
"""
NFT Generator CLI - Main command-line interface for Lucky Cat Syndicate collection generation.
"""

import argparse
import sys
from pathlib import Path
from typing import Optional
import logging

from generator import NFTGenerator
from metadata import MetadataGenerator
from rarity import RarityCalculator
from validator import AssetValidator

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class NFTGeneratorCLI:
    """Command-line interface for NFT generation."""
    
    def __init__(self):
        self.config_dir = Path("config")
        self.assets_dir = Path("assets")
        self.output_dir = Path("output")
        
        # Initialize components
        self.generator = NFTGenerator(self.config_dir, self.assets_dir, self.output_dir)
        self.metadata_gen = MetadataGenerator(self.config_dir, self.output_dir)
        self.rarity_calc = RarityCalculator(self.config_dir, self.output_dir)
        self.validator = AssetValidator(self.config_dir, self.assets_dir, self.output_dir)
    
    def generate(self, supply: Optional[int] = None) -> bool:
        """Generate the complete NFT collection."""
        try:
            logger.info("Starting NFT collection generation...")
            
            # Override supply if provided
            if supply:
                self.generator.collection_config["supply"] = supply
            
            # Validate assets before generation
            logger.info("Validating assets...")
            validation_result = self.validator.run_full_validation()
            
            if not validation_result.success:
                logger.error("Asset validation failed. Please fix issues before generation.")
                
                # Show errors
                errors = [i for i in validation_result.issues if i.severity == "error"]
                for error in errors[:10]:  # Show first 10 errors
                    logger.error(f"  {error.message}")
                
                if len(errors) > 10:
                    logger.error(f"  ... and {len(errors) - 10} more errors")
                
                return False
            
            logger.info("Asset validation passed. Starting generation...")
            
            # Generate images
            combinations = self.generator.generate_collection()
            
            if not combinations:
                logger.error("No NFTs were generated")
                return False
            
            # Generate metadata
            logger.info("Generating metadata...")
            self.metadata_gen.generate_collection_metadata(combinations)
            
            # Generate collection metadata
            self.metadata_gen.generate_collection_json(combinations)
            
            # Generate rarity reports
            logger.info("Generating rarity reports...")
            self.rarity_calc.generate_all_reports(combinations)
            
            # Validate generation output
            logger.info("Validating generated output...")
            generation_validation = self.validator.validate_generation()
            
            if generation_validation:
                logger.warning("Generation validation found issues:")
                for issue in generation_validation[:5]:
                    logger.warning(f"  {issue.message}")
            
            logger.info(f"Successfully generated {len(combinations)} NFTs")
            logger.info(f"Images saved to: {self.output_dir / 'images'}")
            logger.info(f"Metadata saved to: {self.output_dir / 'metadata'}")
            logger.info(f"Reports saved to: {self.output_dir / 'reports'}")
            
            return True
            
        except Exception as e:
            logger.error(f"Generation failed: {str(e)}")
            return False
    
    def validate(self) -> bool:
        """Validate assets and configuration."""
        try:
            logger.info("Running validation...")
            
            result = self.validator.run_full_validation()
            report_path = self.validator.generate_validation_report(result)
            
            # Print summary
            errors = [i for i in result.issues if i.severity == "error"]
            warnings = [i for i in result.issues if i.severity == "warning"]
            
            print(f"\nValidation Summary:")
            print(f"  Status: {'PASS' if result.success else 'FAIL'}")
            print(f"  Total Assets: {result.total_assets}")
            print(f"  Valid Assets: {result.valid_assets}")
            print(f"  Errors: {len(errors)}")
            print(f"  Warnings: {len(warnings)}")
            print(f"  Report: {report_path}")
            
            if errors:
                print(f"\nErrors (first 5):")
                for error in errors[:5]:
                    print(f"  - {error.message}")
            
            if warnings:
                print(f"\nWarnings (first 5):")
                for warning in warnings[:5]:
                    print(f"  - {warning.message}")
            
            return result.success
            
        except Exception as e:
            logger.error(f"Validation failed: {str(e)}")
            return False
    
    def rarity(self) -> bool:
        """Generate rarity reports for existing collection."""
        try:
            logger.info("Generating rarity reports...")
            
            # Check if collection exists
            images_dir = self.output_dir / "images"
            metadata_dir = self.output_dir / "metadata"
            
            if not images_dir.exists() or not metadata_dir.exists():
                logger.error("No generated collection found. Run 'generate' first.")
                return False
            
            # Load existing combinations from metadata
            combinations = []
            import json
            
            for metadata_file in metadata_dir.glob("*.json"):
                try:
                    with open(metadata_file, 'r') as f:
                        metadata = json.load(f)
                    
                    # Extract traits from metadata
                    traits = {}
                    for attr in metadata.get("attributes", []):
                        # Convert display names back to category names
                        trait_type = attr["trait_type"].lower().replace(" ", "_")
                        traits[trait_type] = attr["value"]
                    
                    # Create dummy combination (image_hash and rarity_score will be calculated)
                    from generator import TraitCombination
                    token_id = int(metadata_file.stem)
                    combination = TraitCombination(
                        token_id=token_id,
                        traits=traits,
                        image_hash="",
                        rarity_score=0.0
                    )
                    combinations.append(combination)
                    
                except Exception as e:
                    logger.warning(f"Failed to load {metadata_file}: {e}")
            
            if not combinations:
                logger.error("No valid metadata files found")
                return False
            
            # Sort by token ID
            combinations.sort(key=lambda x: x.token_id)
            
            # Generate reports
            csv_report, json_report, summary_report = self.rarity_calc.generate_all_reports(combinations)
            
            logger.info(f"Rarity reports generated:")
            logger.info(f"  CSV: {csv_report}")
            logger.info(f"  JSON: {json_report}")
            logger.info(f"  Summary: {summary_report}")
            
            return True
            
        except Exception as e:
            logger.error(f"Rarity analysis failed: {str(e)}")
            return False
    
    def update_ipfs(self, cid: str) -> bool:
        """Update image URIs in metadata after IPFS upload."""
        try:
            logger.info(f"Updating image URIs with IPFS CID: {cid}")
            
            self.metadata_gen.update_image_uris(cid)
            
            logger.info("Image URIs updated successfully")
            return True
            
        except Exception as e:
            logger.error(f"IPFS update failed: {str(e)}")
            return False
    
    def clean(self) -> bool:
        """Clean output directories."""
        try:
            logger.info("Cleaning output directories...")
            
            self.generator.clean_output()
            
            logger.info("Output directories cleaned")
            return True
            
        except Exception as e:
            logger.error(f"Clean failed: {str(e)}")
            return False
    
    def status(self) -> bool:
        """Show current status."""
        try:
            print("NFT Generator Status:")
            print("=" * 30)
            
            # Check directories
            config_exists = self.config_dir.exists()
            assets_exists = self.assets_dir.exists()
            output_exists = self.output_dir.exists()
            
            print(f"Config directory: {'✓' if config_exists else '✗'} {self.config_dir}")
            print(f"Assets directory: {'✓' if assets_exists else '✗'} {self.assets_dir}")
            print(f"Output directory: {'✓' if output_exists else '✗'} {self.output_dir}")
            
            if output_exists:
                images_dir = self.output_dir / "images"
                metadata_dir = self.output_dir / "metadata"
                reports_dir = self.output_dir / "reports"
                
                image_count = len(list(images_dir.glob("*.png"))) if images_dir.exists() else 0
                metadata_count = len(list(metadata_dir.glob("*.json"))) if metadata_dir.exists() else 0
                
                print(f"Generated images: {image_count}")
                print(f"Generated metadata: {metadata_count}")
                
                if image_count > 0:
                    print(f"Images: {images_dir}")
                if metadata_count > 0:
                    print(f"Metadata: {metadata_dir}")
                if reports_dir.exists():
                    print(f"Reports: {reports_dir}")
            
            # Show collection info
            if config_exists:
                try:
                    collection_config = self.generator.collection_config
                    print(f"\nCollection Info:")
                    print(f"  Name: {collection_config.get('name', 'Unknown')}")
                    print(f"  Supply: {collection_config.get('supply', 'Unknown')}")
                    print(f"  Base URI: {collection_config.get('base_uri', 'Not set')}")
                except Exception as e:
                    logger.warning(f"Could not load collection config: {e}")
            
            return True
            
        except Exception as e:
            logger.error(f"Status check failed: {str(e)}")
            return False


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="NFT Generator CLI for Lucky Cat Syndicate collection",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py generate                    # Generate full collection
  python main.py generate --supply 500       # Generate 500 NFTs
  python main.py validate                    # Validate assets and config
  python main.py rarity                      # Generate rarity reports
  python main.py update-ipfs CID123          # Update IPFS URIs
  python main.py clean                       # Clean output
  python main.py status                      # Show status
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Generate command
    generate_parser = subparsers.add_parser("generate", help="Generate NFT collection")
    generate_parser.add_argument(
        "--supply", 
        type=int, 
        help="Override collection supply"
    )
    
    # Validate command
    subparsers.add_parser("validate", help="Validate assets and configuration")
    
    # Rarity command
    subparsers.add_parser("rarity", help="Generate rarity reports")
    
    # Update IPFS command
    ipfs_parser = subparsers.add_parser("update-ipfs", help="Update IPFS URIs in metadata")
    ipfs_parser.add_argument("cid", help="IPFS CID for the image folder")
    
    # Clean command
    subparsers.add_parser("clean", help="Clean output directories")
    
    # Status command
    subparsers.add_parser("status", help="Show current status")
    
    # Parse arguments
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Initialize CLI
    try:
        cli = NFTGeneratorCLI()
    except Exception as e:
        logger.error(f"Failed to initialize CLI: {str(e)}")
        sys.exit(1)
    
    # Execute command
    success = False
    
    if args.command == "generate":
        success = cli.generate(args.supply)
    elif args.command == "validate":
        success = cli.validate()
    elif args.command == "rarity":
        success = cli.rarity()
    elif args.command == "update-ipfs":
        success = cli.update_ipfs(args.cid)
    elif args.command == "clean":
        success = cli.clean()
    elif args.command == "status":
        success = cli.status()
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
