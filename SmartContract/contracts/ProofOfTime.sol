// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract ProofOfTime {
    // The time interval required between blocks (in seconds)
    uint public timeInterval = 60; // 1 minute for example

    // The timestamp of the last mined block
    uint public lastMinedTimestamp;

    // The number of blocks mined so far
    uint public blockCount;

    // A mapping of addresses to their balances
    mapping(address => uint) public balances;

    // A reward for finding a valid solution
    uint public constant reward = 1 ether;

    // An event that is emitted when a new block is mined
    event NewBlock(address indexed miner, uint blockNumber, uint timestamp);

    // The constructor sets the initial last mined timestamp
    constructor() {
        lastMinedTimestamp = block.timestamp;
    }

    // A function that allows anyone to mine a new block by waiting for a time interval
    function mine() public {
        // Ensure enough time has passed since the last block was mined
        require(block.timestamp >= lastMinedTimestamp + timeInterval, "Not enough time passed");

        // Update the last mined timestamp
        lastMinedTimestamp = block.timestamp;

        // The sender of the transaction receives the reward
        balances[msg.sender] += reward;

        // The block count is incremented
        blockCount++;

        // The new block event is emitted
        emit NewBlock(msg.sender, blockCount, block.timestamp);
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
