const hre = require("hardhat");
require("dotenv").config();

async function main() {
  const address = process.env.CONTRACT_ADDRESS;

  if (!address) {
    throw new Error("Set CONTRACT_ADDRESS in .env");
  }

  const contract = await hre.ethers.getContractAt("LuckyCatNFT", address);
  const tx = await contract.setReveal(true);
  await tx.wait();

  console.log("Collection revealed.");
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
