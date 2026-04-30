const hre = require("hardhat");
require("dotenv").config();

async function main() {
  const [deployer] = await hre.ethers.getSigners();

  const name = "Lucky Cat NFT";
  const symbol = "LCAT";
  const maxSupply = 10000;
  const publicPrice = hre.ethers.parseEther("0.03");
  const whitelistPrice = hre.ethers.parseEther("0.02");
  const hiddenURI = process.env.HIDDEN_URI || "ipfs://CHANGE_ME/hidden.json";
  const payoutWallet = deployer.address;
  const royaltyReceiver = deployer.address;
  const royaltyFeeNumerator = 500; // 5%. 1000 = 10%

  const LuckyCatNFT = await hre.ethers.getContractFactory("LuckyCatNFT");
  const contract = await LuckyCatNFT.deploy(
    name,
    symbol,
    maxSupply,
    publicPrice,
    whitelistPrice,
    hiddenURI,
    payoutWallet,
    royaltyReceiver,
    royaltyFeeNumerator
  );

  await contract.waitForDeployment();

  console.log("LuckyCatNFT deployed to:", await contract.getAddress());
  console.log("Deployer:", deployer.address);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
