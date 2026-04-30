#!/usr/bin/env python3
"""
Asset Validator - Comprehensive validation system for NFT collection assets and generation.
"""

import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Set
from dataclasses import dataclass
from PIL import Image
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class ValidationIssue:
    """Represents a validation issue."""
    severity: str  # "error", "warning", "info"
    category: str
    message: str
    file_path: Optional[str] = None
    line_number: Optional[int] = None


@dataclass
class ValidationResult:
    """Complete validation result."""
    success: bool
    issues: List[ValidationIssue]
    total_assets: int
    valid_assets: int
    missing_assets: List[str]
    invalid_assets: List[str]


class AssetValidator:
    """Validates NFT collection assets and configuration."""
    
    def __init__(self, config_dir: Path, assets_dir: Path, output_dir: Path):
        self.config_dir = config_dir
        self.assets_dir = assets_dir
        self.output_dir = output_dir
        
        # Load configurations
        self.traits_config = self._load_json("traits.json")
        self.rules_config = self._load_json("rules.json")
        self.collection_config = self._load_json("collection.json")
        
        # Expected canvas size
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
    
    def validate_configurations(self) -> List[ValidationIssue]:
        """Validate all configuration files."""
        issues = []
        
        # Validate traits.json
        traits_issues = self._validate_traits_config()
        issues.extend(traits_issues)
        
        # Validate rules.json
        rules_issues = self._validate_rules_config()
        issues.extend(rules_issues)
        
        # Validate collection.json
        collection_issues = self._validate_collection_config()
        issues.extend(collection_issues)
        
        return issues
    
    def _validate_traits_config(self) -> List[ValidationIssue]:
        """Validate traits configuration."""
        issues = []
        
        if not isinstance(self.traits_config, dict):
            issues.append(ValidationIssue(
                severity="error",
                category="config",
                message="traits.json must be a dictionary"
            ))
            return issues
        
        required_categories = [
            "backgrounds", "base", "fur", "eyes", "mouth",
            "collars", "headgear", "outfits", "props", "effects"
        ]
        
        for category in required_categories:
            if category not in self.traits_config:
                issues.append(ValidationIssue(
                    severity="warning",
                    category="config",
                    message=f"Missing trait category: {category}"
                ))
            else:
                category_issues = self._validate_trait_category(category, self.traits_config[category])
                issues.extend(category_issues)
        
        return issues
    
    def _validate_trait_category(self, category: str, traits: List[Dict]) -> List[ValidationIssue]:
        """Validate a single trait category."""
        issues = []
        
        if not isinstance(traits, list):
            issues.append(ValidationIssue(
                severity="error",
                category="config",
                message=f"Trait category '{category}' must be a list"
            ))
            return issues
        
        trait_names = set()
        trait_files = set()
        
        for i, trait in enumerate(traits):
            if not isinstance(trait, dict):
                issues.append(ValidationIssue(
                    severity="error",
                    category="config",
                    message=f"Trait {i} in '{category}' must be a dictionary",
                    line_number=i + 1
                ))
                continue
            
            # Check required fields
            required_fields = ["name", "file", "weight"]
            for field in required_fields:
                if field not in trait:
                    issues.append(ValidationIssue(
                        severity="error",
                        category="config",
                        message=f"Missing required field '{field}' in trait {i} of '{category}'",
                        line_number=i + 1
                    ))
            
            # Check for duplicate names
            if "name" in trait:
                if trait["name"] in trait_names:
                    issues.append(ValidationIssue(
                        severity="error",
                        category="config",
                        message=f"Duplicate trait name '{trait['name']}' in '{category}'",
                        line_number=i + 1
                    ))
                trait_names.add(trait["name"])
            
            # Check for duplicate files
            if "file" in trait:
                if trait["file"] in trait_files:
                    issues.append(ValidationIssue(
                        severity="warning",
                        category="config",
                        message=f"Duplicate file '{trait['file']}' in '{category}'",
                        line_number=i + 1
                    ))
                trait_files.add(trait["file"])
            
            # Validate weight
            if "weight" in trait:
                if not isinstance(trait["weight"], (int, float)) or trait["weight"] <= 0:
                    issues.append(ValidationIssue(
                        severity="error",
                        category="config",
                        message=f"Invalid weight for trait '{trait.get('name', i)}' in '{category}': must be positive number",
                        line_number=i + 1
                    ))
        
        return issues
    
    def _validate_rules_config(self) -> List[ValidationIssue]:
        """Validate rules configuration."""
        issues = []
        
        # Check layer order
        layer_order = self.rules_config.get("layer_order", [])
        if not isinstance(layer_order, list):
            issues.append(ValidationIssue(
                severity="error",
                category="config",
                message="layer_order must be a list"
            ))
        else:
            # Check if all layer order categories exist in traits
            for layer in layer_order:
                if layer not in self.traits_config:
                    issues.append(ValidationIssue(
                        severity="warning",
                        category="config",
                        message=f"Layer '{layer}' in layer_order not found in traits configuration"
                    ))
        
        # Check canvas size
        canvas_size = self.rules_config.get("canvas_size", {})
        if not isinstance(canvas_size, dict):
            issues.append(ValidationIssue(
                severity="error",
                category="config",
                message="canvas_size must be a dictionary"
            ))
        else:
            if "width" not in canvas_size or "height" not in canvas_size:
                issues.append(ValidationIssue(
                    severity="error",
                    category="config",
                    message="canvas_size must include 'width' and 'height'"
                ))
            else:
                width, height = canvas_size["width"], canvas_size["height"]
                if not isinstance(width, int) or not isinstance(height, int):
                    issues.append(ValidationIssue(
                        severity="error",
                        category="config",
                        message="canvas dimensions must be integers"
                    ))
                elif width <= 0 or height <= 0:
                    issues.append(ValidationIssue(
                        severity="error",
                        category="config",
                        message="canvas dimensions must be positive"
                    ))
        
        return issues
    
    def _validate_collection_config(self) -> List[ValidationIssue]:
        """Validate collection configuration."""
        issues = []
        
        required_fields = ["name", "description", "supply"]
        for field in required_fields:
            if field not in self.collection_config:
                issues.append(ValidationIssue(
                    severity="error",
                    category="config",
                    message=f"Missing required field '{field}' in collection.json"
                ))
        
        # Validate supply
        if "supply" in self.collection_config:
            supply = self.collection_config["supply"]
            if not isinstance(supply, int) or supply <= 0:
                issues.append(ValidationIssue(
                    severity="error",
                    category="config",
                    message="Supply must be a positive integer"
                ))
        
        # Validate padding
        if "padding" in self.collection_config:
            padding = self.collection_config["padding"]
            if not isinstance(padding, int) or padding <= 0:
                issues.append(ValidationIssue(
                    severity="warning",
                    category="config",
                    message="Padding should be a positive integer"
                ))
        
        return issues
    
    def validate_assets(self) -> List[ValidationIssue]:
        """Validate all asset files."""
        issues = []
        total_assets = 0
        valid_assets = 0
        missing_assets = []
        invalid_assets = []
        
        for category, traits in self.traits_config.items():
            category_dir = self.assets_dir / category
            
            if not category_dir.exists():
                issues.append(ValidationIssue(
                    severity="error",
                    category="assets",
                    message=f"Asset directory not found: {category_dir}"
                ))
                continue
            
            for trait in traits:
                if "file" not in trait:
                    continue
                
                total_assets += 1
                file_path = category_dir / trait["file"]
                
                # Skip "none.png" files (they may not exist)
                if trait["file"] == "none.png":
                    valid_assets += 1
                    continue
                
                if not file_path.exists():
                    missing_assets.append(str(file_path))
                    issues.append(ValidationIssue(
                        severity="error",
                        category="assets",
                        message=f"Asset file not found: {file_path}",
                        file_path=str(file_path)
                    ))
                    continue
                
                # Validate image file
                image_issues = self._validate_image_file(file_path, category)
                issues.extend(image_issues)
                
                if not any(issue.severity == "error" for issue in image_issues):
                    valid_assets += 1
                else:
                    invalid_assets.append(str(file_path))
        
        # Log summary
        logger.info(f"Asset validation complete: {valid_assets}/{total_assets} valid assets")
        if missing_assets:
            logger.error(f"Missing assets: {len(missing_assets)} files")
        if invalid_assets:
            logger.error(f"Invalid assets: {len(invalid_assets)} files")
        
        return issues
    
    def _validate_image_file(self, file_path: Path, category: str) -> List[ValidationIssue]:
        """Validate a single image file."""
        issues = []
        
        try:
            with Image.open(file_path) as img:
                # Check if it's a PNG
                if img.format != "PNG":
                    issues.append(ValidationIssue(
                        severity="warning",
                        category="assets",
                        message=f"Asset {file_path.name} is not PNG format (found {img.format})",
                        file_path=str(file_path)
                    ))
                
                # Check dimensions
                if img.size != (self.canvas_size["width"], self.canvas_size["height"]):
                    issues.append(ValidationIssue(
                        severity="warning",
                        category="assets",
                        message=f"Asset {file_path.name} has incorrect dimensions: {img.size} (expected {self.canvas_size['width']}x{self.canvas_size['height']})",
                        file_path=str(file_path)
                    ))
                
                # Check for transparency
                if img.mode not in ["RGBA", "LA"]:
                    issues.append(ValidationIssue(
                        severity="warning",
                        category="assets",
                        message=f"Asset {file_path.name} may not have transparency (mode: {img.mode})",
                        file_path=str(file_path)
                    ))
                
                # Check if image is completely transparent (except for backgrounds)
                if category != "backgrounds":
                    if self._is_fully_transparent(img):
                        issues.append(ValidationIssue(
                            severity="warning",
                            category="assets",
                            message=f"Asset {file_path.name} appears to be fully transparent",
                            file_path=str(file_path)
                        ))
        
        except Exception as e:
            issues.append(ValidationIssue(
                severity="error",
                category="assets",
                message=f"Cannot load image {file_path.name}: {str(e)}",
                file_path=str(file_path)
            ))
        
        return issues
    
    def _is_fully_transparent(self, img: Image.Image) -> bool:
        """Check if an image is completely transparent."""
        if img.mode != "RGBA":
            return False
        
        # Sample pixels to check transparency
        width, height = img.size
        sample_points = [
            (0, 0), (width//2, 0), (width-1, 0),
            (0, height//2), (width//2, height//2), (width-1, height//2),
            (0, height-1), (width//2, height-1), (width-1, height-1)
        ]
        
        for x, y in sample_points:
            if x < width and y < height:
                r, g, b, a = img.getpixel((x, y))
                if a > 0:  # Found non-transparent pixel
                    return False
        
        return True
    
    def validate_generation(self) -> List[ValidationIssue]:
        """Validate generated output."""
        issues = []
        
        # Check if output directories exist and have expected content
        images_dir = self.output_dir / "images"
        metadata_dir = self.output_dir / "metadata"
        
        supply = self.collection_config.get("supply", 0)
        
        # Validate images
        if images_dir.exists():
            image_files = list(images_dir.glob("*.png"))
            if len(image_files) != supply:
                issues.append(ValidationIssue(
                    severity="error",
                    category="generation",
                    message=f"Image count mismatch: found {len(image_files)}, expected {supply}"
                ))
            
            # Validate each image
            for img_file in image_files:
                img_issues = self._validate_generated_image(img_file)
                issues.extend(img_issues)
        else:
            issues.append(ValidationIssue(
                severity="error",
                category="generation",
                message="Images output directory not found"
            ))
        
        # Validate metadata
        if metadata_dir.exists():
            metadata_files = list(metadata_dir.glob("*.json"))
            if len(metadata_files) != supply:
                issues.append(ValidationIssue(
                    severity="error",
                    category="generation",
                    message=f"Metadata count mismatch: found {len(metadata_files)}, expected {supply}"
                ))
            
            # Validate each metadata file
            for meta_file in metadata_files:
                meta_issues = self._validate_metadata_file(meta_file)
                issues.extend(meta_issues)
        else:
            issues.append(ValidationIssue(
                severity="error",
                category="generation",
                message="Metadata output directory not found"
            ))
        
        # Check for matching image/metadata pairs
        if images_dir.exists() and metadata_dir.exists():
            image_names = {f.stem for f in images_dir.glob("*.png")}
            metadata_names = {f.stem for f in metadata_dir.glob("*.json")}
            
            missing_metadata = image_names - metadata_names
            missing_images = metadata_names - image_names
            
            if missing_metadata:
                issues.append(ValidationIssue(
                    severity="error",
                    category="generation",
                    message=f"Missing metadata for tokens: {sorted(missing_metadata)}"
                ))
            
            if missing_images:
                issues.append(ValidationIssue(
                    severity="error",
                    category="generation",
                    message=f"Missing images for tokens: {sorted(missing_images)}"
                ))
        
        return issues
    
    def _validate_generated_image(self, file_path: Path) -> List[ValidationIssue]:
        """Validate a generated image."""
        issues = []
        
        try:
            with Image.open(file_path) as img:
                # Check dimensions
                if img.size != (self.canvas_size["width"], self.canvas_size["height"]):
                    issues.append(ValidationIssue(
                        severity="error",
                        category="generation",
                        message=f"Generated image {file_path.name} has incorrect dimensions: {img.size}",
                        file_path=str(file_path)
                    ))
                
                # Check if image is not empty
                if self._is_fully_transparent(img):
                    issues.append(ValidationIssue(
                        severity="error",
                        category="generation",
                        message=f"Generated image {file_path.name} appears to be empty/transparent",
                        file_path=str(file_path)
                    ))
        
        except Exception as e:
            issues.append(ValidationIssue(
                severity="error",
                category="generation",
                message=f"Cannot load generated image {file_path.name}: {str(e)}",
                file_path=str(file_path)
            ))
        
        return issues
    
    def _validate_metadata_file(self, file_path: Path) -> List[ValidationIssue]:
        """Validate a generated metadata file."""
        issues = []
        
        try:
            with open(file_path, 'r') as f:
                metadata = json.load(f)
            
            # Check required fields
            required_fields = ["name", "description", "image", "attributes"]
            for field in required_fields:
                if field not in metadata:
                    issues.append(ValidationIssue(
                        severity="error",
                        category="generation",
                        message=f"Missing required field '{field}' in metadata {file_path.name}",
                        file_path=str(file_path)
                    ))
            
            # Validate attributes
            if "attributes" in metadata:
                if not isinstance(metadata["attributes"], list):
                    issues.append(ValidationIssue(
                        severity="error",
                        category="generation",
                        message=f"Invalid attributes format in metadata {file_path.name}: must be list",
                        file_path=str(file_path)
                    ))
                else:
                    for i, attr in enumerate(metadata["attributes"]):
                        if not isinstance(attr, dict):
                            issues.append(ValidationIssue(
                                severity="error",
                                category="generation",
                                message=f"Invalid attribute {i} in metadata {file_path.name}: must be object",
                                file_path=str(file_path)
                            ))
                        else:
                            if "trait_type" not in attr or "value" not in attr:
                                issues.append(ValidationIssue(
                                    severity="error",
                                    category="generation",
                                    message=f"Missing trait_type or value in attribute {i} of metadata {file_path.name}",
                                    file_path=str(file_path)
                                ))
        
        except json.JSONDecodeError as e:
            issues.append(ValidationIssue(
                severity="error",
                category="generation",
                message=f"Invalid JSON in metadata {file_path.name}: {str(e)}",
                file_path=str(file_path)
            ))
        except Exception as e:
            issues.append(ValidationIssue(
                severity="error",
                category="generation",
                message=f"Cannot read metadata {file_path.name}: {str(e)}",
                file_path=str(file_path)
            ))
        
        return issues
    
    def run_full_validation(self) -> ValidationResult:
        """Run complete validation suite."""
        logger.info("Starting full validation...")
        
        all_issues = []
        
        # Validate configurations
        config_issues = self.validate_configurations()
        all_issues.extend(config_issues)
        
        # Validate assets
        asset_issues = self.validate_assets()
        all_issues.extend(asset_issues)
        
        # Validate generation (if output exists)
        if self.output_dir.exists():
            generation_issues = self.validate_generation()
            all_issues.extend(generation_issues)
        
        # Categorize issues
        errors = [i for i in all_issues if i.severity == "error"]
        warnings = [i for i in all_issues if i.severity == "warning"]
        info = [i for i in all_issues if i.severity == "info"]
        
        # Count assets
        total_assets = sum(len(traits) for traits in self.traits_config.values())
        missing_assets = [i.file_path for i in all_issues if i.category == "assets" and i.severity == "error"]
        invalid_assets = [i.file_path for i in all_issues if i.category == "assets" and i.severity == "error"]
        valid_assets = total_assets - len(set(missing_assets + invalid_assets))
        
        success = len(errors) == 0
        
        logger.info(f"Validation complete: {len(errors)} errors, {len(warnings)} warnings, {len(info)} info")
        
        return ValidationResult(
            success=success,
            issues=all_issues,
            total_assets=total_assets,
            valid_assets=valid_assets,
            missing_assets=missing_assets,
            invalid_assets=invalid_assets
        )
    
    def generate_validation_report(self, result: ValidationResult) -> Path:
        """Generate detailed validation report."""
        reports_dir = self.output_dir / "reports"
        reports_dir.mkdir(parents=True, exist_ok=True)
        
        report_path = reports_dir / "validation_report.txt"
        
        with open(report_path, 'w') as f:
            f.write("NFT Generator - Validation Report\n")
            f.write("=" * 40 + "\n\n")
            
            f.write(f"Overall Status: {'PASS' if result.success else 'FAIL'}\n")
            f.write(f"Total Assets: {result.total_assets}\n")
            f.write(f"Valid Assets: {result.valid_assets}\n")
            f.write(f"Missing Assets: {len(result.missing_assets)}\n")
            f.write(f"Invalid Assets: {len(result.invalid_assets)}\n\n")
            
            # Group issues by severity
            errors = [i for i in result.issues if i.severity == "error"]
            warnings = [i for i in result.issues if i.severity == "warning"]
            info = [i for i in result.issues if i.severity == "info"]
            
            if errors:
                f.write("ERRORS:\n")
                f.write("-" * 20 + "\n")
                for error in errors:
                    f.write(f"[{error.category.upper()}] {error.message}")
                    if error.file_path:
                        f.write(f" ({error.file_path})")
                    f.write("\n")
                f.write("\n")
            
            if warnings:
                f.write("WARNINGS:\n")
                f.write("-" * 20 + "\n")
                for warning in warnings:
                    f.write(f"[{warning.category.upper()}] {warning.message}")
                    if warning.file_path:
                        f.write(f" ({warning.file_path})")
                    f.write("\n")
                f.write("\n")
            
            if info:
                f.write("INFO:\n")
                f.write("-" * 20 + "\n")
                for info_item in info:
                    f.write(f"[{info_item.category.upper()}] {info_item.message}")
                    if info_item.file_path:
                        f.write(f" ({info_item.file_path})")
                    f.write("\n")
        
        logger.info(f"Validation report generated: {report_path}")
        return report_path


if __name__ == "__main__":
    # Example usage
    config_dir = Path("config")
    assets_dir = Path("assets")
    output_dir = Path("output")
    
    validator = AssetValidator(config_dir, assets_dir, output_dir)
    result = validator.run_full_validation()
    report_path = validator.generate_validation_report(result)
    
    print(f"Validation {'PASSED' if result.success else 'FAILED'}")
    print(f"Report: {report_path}")
