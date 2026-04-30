# Lucky Cat Syndicate NFT Generator

A comprehensive Python-based NFT collection generation pipeline for creating unique Maneki-neko lucky cat collectibles with layered artwork, metadata, and rarity analysis.

**This is part of the complete Lucky Cat Syndicate project** - see the main project README for the full workflow including smart contract deployment.

## Features

- **Layered Image Generation**: Compose NFTs from transparent PNG layers
- **Trait Configuration**: Flexible JSON-based trait and rarity system
- **Rules Engine**: Prevent invalid trait combinations
- **OpenSea Metadata**: Generate marketplace-compatible JSON metadata
- **Rarity Analysis**: Comprehensive rarity scoring and reporting
- **Asset Validation**: Pre-generation asset checking
- **CLI Interface**: Easy-to-use command-line tools
- **IPFS Ready**: Built-in IPFS URI management

## Project Structure

```
nft-generator/
├── assets/
│   ├── backgrounds/     # Background layer images
│   ├── base/           # Base cat pose images
│   ├── fur/            # Fur color/texture images
│   ├── eyes/           # Eye style images
│   ├── mouth/          # Mouth expression images
│   ├── collars/        # Collar/accessory images
│   ├── headgear/       # Headwear images
│   ├── outfits/        # Clothing/outfit images
│   ├── props/          # Hand-held prop images
│   └── effects/        # Special effect overlays
├── config/
│   ├── traits.json     # Trait definitions and weights
│   ├── rules.json      # Combination rules and restrictions
│   └── collection.json # Collection metadata and settings
├── output/
│   ├── images/         # Generated NFT images
│   ├── metadata/       # OpenSea metadata JSON files
│   └── reports/        # Rarity and validation reports
├── generator.py        # Core image generation logic
├── metadata.py         # Metadata generation
├── rarity.py           # Rarity calculation and reporting
├── validator.py        # Asset and generation validation
├── main.py             # CLI interface
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Installation

1. **Clone or download the project**
2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**:
   ```bash
   python main.py status
   ```

## Quick Start

### 1. Prepare Your Assets

Place your transparent PNG files in the appropriate asset directories:

- All images should be **1024x1024 pixels** (configurable in `config/rules.json`)
- Use **PNG format with transparency**
- Name files according to your `config/traits.json` configuration

Example asset placement:
```
assets/
├── backgrounds/
│   ├── tokyo_skyline.png
│   ├── zen_garden.png
│   └── cherry_blossom.png
├── fur/
│   ├── white.png
│   ├── black.png
│   └── calico.png
└── eyes/
    ├── normal_eyes.png
    └── happy_eyes.png
```

### 2. Configure Your Collection

Edit the configuration files in `config/`:

#### `config/traits.json`
Define your traits and their rarity weights:

```json
{
  "fur": [
    {
      "name": "White",
      "file": "white.png",
      "weight": 40
    },
    {
      "name": "Black", 
      "file": "black.png",
      "weight": 25
    }
  ]
}
```

#### `config/collection.json`
Set collection metadata:

```json
{
  "name": "Lucky Cat Syndicate",
  "description": "A modern lucky cat collectible from the official collection.",
  "supply": 1000,
  "base_uri": "ipfs://REPLACE_WITH_CID/"
}
```

#### `config/rules.json`
Configure trait combination rules and restrictions.

### 3. Validate Your Assets

Before generation, validate your assets:

```bash
python main.py validate
```

This checks:
- All required asset files exist
- Images have correct dimensions
- PNG format with transparency
- Configuration file validity

### 4. Generate Your Collection

Generate the full collection:

```bash
python main.py generate
```

Or specify a custom supply:

```bash
python main.py generate --supply 500
```

### 5. Review Results

Check your generated files:

```bash
python main.py status
```

Generated content will be in:
- `output/images/` - PNG images (001.png, 002.png, etc.)
- `output/metadata/` - JSON metadata files
- `output/reports/` - Rarity and validation reports

## CLI Commands

### `python main.py generate [--supply N]`
Generate the complete NFT collection.

**Options:**
- `--supply N`: Override the collection supply

**Example:**
```bash
python main.py generate --supply 500
```

### `python main.py validate`
Validate assets and configuration files.

**Checks:**
- Asset file existence
- Image dimensions and format
- Configuration validity
- Trait naming conflicts

### `python main.py rarity`
Generate rarity analysis reports.

**Outputs:**
- `reports/rarity_report.csv` - Detailed CSV data
- `reports/rarity_report.json` - Complete JSON analysis
- `reports/rarity_summary.txt` - Human-readable summary

### `python main.py update-ipfs <CID>`
Update image URIs in metadata after IPFS upload.

**Example:**
```bash
python main.py update-ipfs QmXxx...123
```

### `python main.py clean`
Clean all output directories.

**Removes:**
- Generated images
- Metadata files
- Reports

### `python main.py status`
Show current project status.

**Displays:**
- Directory structure
- Generated file counts
- Collection information
- Configuration status

## Configuration Guide

### Traits Configuration (`config/traits.json`)

Each trait category contains an array of trait objects:

```json
{
  "category_name": [
    {
      "name": "Display Name",
      "file": "filename.png", 
      "weight": 50,
      "conflicts": ["OtherTrait1", "OtherTrait2"],
      "required": ["RequiredTrait1"]
    }
  ]
}
```

**Fields:**
- `name`: Display name for the trait
- `file`: PNG filename
- `weight`: Rarity weight (higher = more common)
- `conflicts`: Optional list of conflicting traits
- `required`: Optional list of required traits

### Rules Configuration (`config/rules.json`)

#### Conflicts
Prevent specific trait combinations:

```json
{
  "conflicts": [
    {
      "description": "Samurai Helmet cannot combine with Crown",
      "traits": {
        "headgear": ["Samurai Helmet", "Crown"]
      }
    }
  ]
}
```

#### Requirements
Apply weight bonuses based on conditions:

```json
{
  "requirements": [
    {
      "description": "Samurai Armor increases Katana chance",
      "condition": {"outfits": "Samurai Armor"},
      "effect": {
        "props": {"Katana": {"weight_bonus": 20}}
      }
    }
  ]
}
```

#### Restrictions
Apply general rules:

```json
{
  "restrictions": [
    {
      "description": "Max one headgear item",
      "rule": "single_item_per_category",
      "category": "headgear",
      "exclude_none": true
    }
  ]
}
```

### Collection Configuration (`config/collection.json`)

```json
{
  "name": "Collection Name",
  "description": "Collection description",
  "symbol": "SYMBOL",
  "supply": 1000,
  "base_uri": "ipfs://REPLACE_WITH_CID/",
  "external_url": "https://yourwebsite.com",
  "royalty": {
    "bps": 250,
    "payout_address": "0x..."
  }
}
```

## IPFS Upload Guide

### 1. Upload Images to IPFS

Use your preferred IPFS client to upload the `output/images/` folder:

```bash
# Using IPFS Desktop or CLI
ipfs add -r output/images/
```

### 2. Update Metadata

Once you have the IPFS CID, update your metadata:

```bash
python main.py update-ipfs YOUR_CID_HERE
```

This replaces the placeholder IPFS URI in all metadata files.

### 3. Upload Metadata

Upload the updated `output/metadata/` folder to IPFS:

```bash
ipfs add -r output/metadata/
```

### 4. Set Base URI

Update your smart contract's base URI to point to your metadata CID.

## Asset Guidelines

### Image Requirements
- **Format**: PNG with transparency
- **Size**: 1024x1024 pixels (configurable)
- **Color Mode**: RGBA (for transparency)
- **Resolution**: 300 DPI recommended

### Layer Order
Images are composed in this order (configurable in `rules.json`):
1. Backgrounds
2. Base
3. Fur
4. Eyes
5. Mouth
6. Collars
7. Outfits
8. Headgear
9. Props
10. Effects

### Best Practices
- Use consistent lighting across layers
- Ensure proper alignment of features
- Test layer combinations visually
- Keep file sizes reasonable (< 1MB per layer)
- Use descriptive filenames

## Rarity System

### Rarity Tiers
The system uses these default rarity tiers (configurable):

- **Common**: 0-50% of supply
- **Uncommon**: 50-80% of supply  
- **Rare**: 80-95% of supply
- **Epic**: 95-99% of supply
- **Legendary**: 99-100% of supply

### Rarity Score Calculation
Each NFT receives a rarity score based on:
- Individual trait rarity percentages
- Trait weight configurations
- Combination uniqueness

### Reports
The system generates multiple report formats:
- **CSV**: Spreadsheet-friendly data
- **JSON**: Complete analysis data
- **TXT**: Human-readable summary

## Troubleshooting

### Common Issues

#### "Asset file not found"
- Check file paths in `traits.json`
- Verify files exist in correct directories
- Ensure filenames match exactly (case-sensitive)

#### "Invalid image dimensions"
- Resize all images to match canvas size
- Update `canvas_size` in `rules.json` if needed

#### "Duplicate combinations"
- Reduce collection size or add more trait variety
- Check trait weight configurations

#### "Generation failed"
- Run `python main.py validate` first
- Check error logs for specific issues
- Verify all dependencies are installed

### Performance Tips
- Use SSD storage for faster I/O
- Ensure sufficient RAM for large collections
- Consider batch processing for very large supplies

## Advanced Usage

### Custom Layer Order
Modify the `layer_order` array in `config/rules.json`:

```json
{
  "layer_order": [
    "backgrounds",
    "base",
    "fur",
    "eyes",
    "mouth",
    "collars",
    "outfits", 
    "headgear",
    "props",
    "effects"
  ]
}
```

### Custom Canvas Size
Update the canvas dimensions in `config/rules.json`:

```json
{
  "canvas_size": {
    "width": 2048,
    "height": 2048
  }
}
```

### Programmatic Usage
Import modules directly in Python:

```python
from generator import NFTGenerator
from metadata import MetadataGenerator

# Initialize
generator = NFTGenerator(Path("config"), Path("assets"), Path("output"))

# Generate collection
combinations = generator.generate_collection()

# Generate metadata
metadata_gen = MetadataGenerator(Path("config"), Path("output"))
metadata_gen.generate_collection_metadata(combinations)
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions:
1. Check this README first
2. Run `python main.py validate` to diagnose problems
3. Review generated reports in `output/reports/`
4. Check error logs for detailed information

---

**Happy generating! 🐱✨**
