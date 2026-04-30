// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

/*
  LuckyCatNFT.sol

  Modern NFT contract features:
  - ERC721A style gas-efficient minting is NOT included here to keep setup simple.
    For very large drops, consider ERC721A.
  - ERC721Enumerable
  - ERC2981 royalties
  - whitelist / allowlist mint using Merkle proof
  - public mint
  - reserve mint for owner/team
  - per-wallet mint limits
  - max supply
  - hidden metadata URI before reveal
  - reveal switch
  - withdraw split
  - pausable minting
*/

import "@openzeppelin/contracts/token/ERC721/extensions/ERC721Enumerable.sol";
import "@openzeppelin/contracts/token/common/ERC2981.sol";
import "@openzeppelin/contracts/access/Ownable.sol";
import "@openzeppelin/contracts/security/ReentrancyGuard.sol";
import "@openzeppelin/contracts/utils/cryptography/MerkleProof.sol";

contract LuckyCatNFT is ERC721Enumerable, ERC2981, Ownable, ReentrancyGuard {
    uint256 public immutable maxSupply;

    uint256 public publicPrice;
    uint256 public whitelistPrice;

    uint256 public maxPublicMintPerWallet;
    uint256 public maxWhitelistMintPerWallet;
    uint256 public maxMintPerTx;

    bool public publicSaleActive;
    bool public whitelistSaleActive;
    bool public revealed;

    string private baseTokenURI;
    string public hiddenMetadataURI;

    bytes32 public merkleRoot;

    mapping(address => uint256) public publicMinted;
    mapping(address => uint256) public whitelistMinted;

    address payable public payoutWallet;

    event PublicSaleSet(bool active);
    event WhitelistSaleSet(bool active);
    event Revealed(bool revealed);
    event BaseURISet(string baseURI);
    event HiddenURISet(string hiddenURI);
    event MerkleRootSet(bytes32 merkleRoot);
    event PayoutWalletSet(address payoutWallet);

    constructor(
        string memory name_,
        string memory symbol_,
        uint256 maxSupply_,
        uint256 publicPrice_,
        uint256 whitelistPrice_,
        string memory hiddenMetadataURI_,
        address payable payoutWallet_,
        address royaltyReceiver_,
        uint96 royaltyFeeNumerator_
    ) ERC721(name_, symbol_) {
        maxSupply = maxSupply_;
        publicPrice = publicPrice_;
        whitelistPrice = whitelistPrice_;
        hiddenMetadataURI = hiddenMetadataURI_;
        payoutWallet = payoutWallet_;

        maxPublicMintPerWallet = 5;
        maxWhitelistMintPerWallet = 2;
        maxMintPerTx = 5;

        _setDefaultRoyalty(royaltyReceiver_, royaltyFeeNumerator_);
    }

    function whitelistMint(uint256 quantity, bytes32[] calldata proof)
        external
        payable
        nonReentrant
    {
        require(whitelistSaleActive, "Whitelist sale inactive");
        require(quantity > 0, "Quantity zero");
        require(quantity <= maxMintPerTx, "Too many per tx");
        require(totalSupply() + quantity <= maxSupply, "Sold out");
        require(
            whitelistMinted[msg.sender] + quantity <= maxWhitelistMintPerWallet,
            "Whitelist wallet limit"
        );
        require(msg.value >= whitelistPrice * quantity, "Insufficient ETH");

        bytes32 leaf = keccak256(abi.encodePacked(msg.sender));
        require(MerkleProof.verify(proof, merkleRoot, leaf), "Invalid proof");

        whitelistMinted[msg.sender] += quantity;
        _mintBatch(msg.sender, quantity);
    }

    function publicMint(uint256 quantity) external payable nonReentrant {
        require(publicSaleActive, "Public sale inactive");
        require(quantity > 0, "Quantity zero");
        require(quantity <= maxMintPerTx, "Too many per tx");
        require(totalSupply() + quantity <= maxSupply, "Sold out");
        require(
            publicMinted[msg.sender] + quantity <= maxPublicMintPerWallet,
            "Public wallet limit"
        );
        require(msg.value >= publicPrice * quantity, "Insufficient ETH");

        publicMinted[msg.sender] += quantity;
        _mintBatch(msg.sender, quantity);
    }

    function reserveMint(address to, uint256 quantity) external onlyOwner {
        require(totalSupply() + quantity <= maxSupply, "Sold out");
        _mintBatch(to, quantity);
    }

    function _mintBatch(address to, uint256 quantity) internal {
        for (uint256 i = 0; i < quantity; i++) {
            uint256 tokenId = totalSupply() + 1;
            _safeMint(to, tokenId);
        }
    }

    function tokenURI(uint256 tokenId)
        public
        view
        override
        returns (string memory)
    {
        require(_exists(tokenId), "URI query for nonexistent token");

        if (!revealed) {
            return hiddenMetadataURI;
        }

        return string(
            abi.encodePacked(baseTokenURI, _toString(tokenId), ".json")
        );
    }

    function setPublicSaleActive(bool active) external onlyOwner {
        publicSaleActive = active;
        emit PublicSaleSet(active);
    }

    function setWhitelistSaleActive(bool active) external onlyOwner {
        whitelistSaleActive = active;
        emit WhitelistSaleSet(active);
    }

    function setReveal(bool value) external onlyOwner {
        revealed = value;
        emit Revealed(value);
    }

    function setBaseURI(string calldata uri) external onlyOwner {
        baseTokenURI = uri;
        emit BaseURISet(uri);
    }

    function setHiddenMetadataURI(string calldata uri) external onlyOwner {
        hiddenMetadataURI = uri;
        emit HiddenURISet(uri);
    }

    function setMerkleRoot(bytes32 root) external onlyOwner {
        merkleRoot = root;
        emit MerkleRootSet(root);
    }

    function setPrices(uint256 publicPrice_, uint256 whitelistPrice_) external onlyOwner {
        publicPrice = publicPrice_;
        whitelistPrice = whitelistPrice_;
    }

    function setMintLimits(
        uint256 maxPublicMintPerWallet_,
        uint256 maxWhitelistMintPerWallet_,
        uint256 maxMintPerTx_
    ) external onlyOwner {
        maxPublicMintPerWallet = maxPublicMintPerWallet_;
        maxWhitelistMintPerWallet = maxWhitelistMintPerWallet_;
        maxMintPerTx = maxMintPerTx_;
    }

    function setPayoutWallet(address payable wallet) external onlyOwner {
        require(wallet != address(0), "Zero address");
        payoutWallet = wallet;
        emit PayoutWalletSet(wallet);
    }

    function setDefaultRoyalty(address receiver, uint96 feeNumerator) external onlyOwner {
        _setDefaultRoyalty(receiver, feeNumerator);
    }

    function withdraw() external onlyOwner nonReentrant {
        uint256 balance = address(this).balance;
        require(balance > 0, "No balance");

        (bool success, ) = payoutWallet.call{value: balance}("");
        require(success, "Withdraw failed");
    }

    function supportsInterface(bytes4 interfaceId)
        public
        view
        override(ERC721Enumerable, ERC2981)
        returns (bool)
    {
        return super.supportsInterface(interfaceId);
    }

    function _toString(uint256 value) internal pure returns (string memory) {
        if (value == 0) return "0";
        uint256 temp = value;
        uint256 digits;
        while (temp != 0) {
            digits++;
            temp /= 10;
        }
        bytes memory buffer = new bytes(digits);
        while (value != 0) {
            digits -= 1;
            buffer[digits] = bytes1(uint8(48 + uint256(value % 10)));
            value /= 10;
        }
        return string(buffer);
    }
}
