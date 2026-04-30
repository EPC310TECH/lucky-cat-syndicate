const hre = require("hardhat");
require("dotenv").config();

async function main() {
  const address = process.env.CONTRACT_ADDRESS;
  const baseURI = process.env.BASE_URI;

  if (!address || !baseURI) {
    throw new Error("Set CONTRACT_ADDRESS and BASE_URI in .env");
  }

  const contract = await hre.ethers.getContractAt("LuckyCatNFT", address);
  const tx = await contract.setBaseURI(baseURI);
  await tx.wait();

  console.log("Base URI set:", baseURI);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
