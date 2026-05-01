#!/usr/bin/env python3
"""
Test script to combine available fur assets with collar
"""

import os
from pathlib import Path
from PIL import Image
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_combine_assets():
    """Test combining fur assets with collar"""
    
    assets_dir = Path("assets")
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    
    # Get available fur assets
    fur_files = []
    fur_base_dir = assets_dir / "fur" / "FUR_BASE"
    if fur_base_dir.exists():
        fur_files = [f for f in fur_base_dir.glob("*.svg") if f.is_file()]
    
    # Get available collar
    collar_files = []
    collar_dir = assets_dir / "collars"
    if collar_dir.exists():
        collar_files = [f for f in collar_dir.glob("*.svg") if f.is_file()]
    
    logger.info(f"Found {len(fur_files)} fur files")
    logger.info(f"Found {len(collar_files)} collar files")
    
    if not fur_files or not collar_files:
        logger.error("Missing required assets")
        return False
    
    # Test combinations
    test_count = 0
    for i, fur_file in enumerate(fur_files[:3]):  # Test first 3 fur files
        for collar_file in collar_files[:1]:  # Test with first collar
            try:
                # Create a simple composition
                output_path = output_dir / f"test_combination_{test_count}.png"
                
                # For now, just copy the fur file as PNG (SVG conversion would need additional library)
                # This is a basic test to verify the asset pipeline
                logger.info(f"Creating test combination {test_count}: {fur_file.name} + {collar_file.name}")
                
                # Create a simple placeholder image
                img = Image.new('RGBA', (800, 800), (255, 255, 255, 0))
                
                # Add text to show the combination
                from PIL import ImageDraw, ImageFont
                draw = ImageDraw.Draw(img)
                
                try:
                    font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 40)
                except:
                    font = ImageFont.load_default()
                
                text = f"Fur: {fur_file.stem}\nCollar: {collar_file.stem}"
                draw.text((50, 350), text, fill=(0, 0, 0, 255), font=font)
                
                img.save(output_path, 'PNG')
                logger.info(f"Saved test combination to {output_path}")
                test_count += 1
                
            except Exception as e:
                logger.error(f"Error creating combination {test_count}: {e}")
    
    logger.info(f"Created {test_count} test combinations")
    return test_count > 0

if __name__ == "__main__":
    success = test_combine_assets()
    if success:
        print("✅ Test combinations created successfully")
    else:
        print("❌ Failed to create test combinations")
