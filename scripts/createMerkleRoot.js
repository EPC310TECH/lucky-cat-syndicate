const fs = require("fs");
const keccak256 = require("keccak256");
const { MerkleTree } = require("merkletreejs");

// Put one wallet address per line in whitelist.txt
const addresses = fs
  .readFileSync("whitelist.txt", "utf8")
  .split(/\r?\n/)
  .map((x) => x.trim())
  .filter(Boolean);

const leaves = addresses.map((addr) => keccak256(addr));
const tree = new MerkleTree(leaves, keccak256, { sortPairs: true });

const root = tree.getHexRoot();

const proofs = {};
for (const address of addresses) {
  proofs[address] = tree.getHexProof(keccak256(address));
}

fs.writeFileSync("merkle-root.txt", root);
fs.writeFileSync("merkle-proofs.json", JSON.stringify(proofs, null, 2));

console.log("Merkle root:", root);
console.log("Proofs saved to merkle-proofs.json");
