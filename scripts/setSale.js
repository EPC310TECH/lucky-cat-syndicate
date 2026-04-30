const hre = require("hardhat");
require("dotenv").config();

async function main() {
  const address = process.env.CONTRACT_ADDRESS;
  if (!address) throw new Error("Set CONTRACT_ADDRESS in .env");

  const contract = await hre.ethers.getContractAt("LuckyCatNFT", address);

  // Edit these before running.
  await (await contract.setWhitelistSaleActive(false)).wait();
  await (await contract.setPublicSaleActive(true)).wait();

  console.log("Sale settings updated.");
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
