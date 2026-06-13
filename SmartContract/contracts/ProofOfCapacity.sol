// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract ProofOfCapacity {
    // The size of the plot in bytes
    uint public constant plotSize = 1024; // For example, 1KB plot

    // The challenge is a random value that changes with every new block
    bytes32 public challenge;

    // The number of blocks mined so far
    uint public blockCount;

    // A mapping of addresses to their balances
    mapping(address => uint) public balances;

    // A reward for finding a valid solution
    uint public constant reward = 1 ether;

    // An event that is emitted when a new block is mined
    event NewBlock(address indexed miner, uint blockNumber, bytes32 challenge, bytes32 solution, uint timestamp);

    // The constructor sets the initial challenge
    constructor() {
        challenge = blockhash(block.number - 1);
    }

    // A function that allows anyone to mine a new block by providing a valid solution
    function mine(bytes32[] memory solution) public {
        // Validate that the solution size matches the plot size
        require(solution.length == plotSize, "Invalid solution size");

        // Validate the solution
        require(keccak256(abi.encodePacked(challenge, solution)) < challenge, "Invalid solution");

        // The sender of the transaction receives the reward
        balances[msg.sender] += reward;

        // A new challenge is generated from the previous solution
        challenge = keccak256(abi.encodePacked(challenge, solution));

        // The block count is incremented
        blockCount++;

        // The new block event is emitted
        emit NewBlock(msg.sender, blockCount, challenge, keccak256(abi.encodePacked(challenge, solution)), block.timestamp);
    }

    // A function that allows anyone to transfer their balance to another address along with a string message
    function transferWithMessage(address to, uint amount, string memory message) public {
        // The sender must have enough balance
        require(balances[msg.sender] >= amount, "Insufficient balance");

        // The balance is deducted from the sender and added to the receiver
        balances[msg.sender] -= amount;
        balances[to] += amount;

        // Emit an event with the transfer message
        emit TransferWithMessage(msg.sender, to, amount, message);
    }

    // Event emitted when a transfer is made along with a message
    event TransferWithMessage(address indexed from, address indexed to, uint amount, string message);
}
