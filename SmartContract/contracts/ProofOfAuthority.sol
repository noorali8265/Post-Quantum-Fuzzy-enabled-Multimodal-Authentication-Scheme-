// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract ProofOfAuthority {
    // The authority addresses
    address[] public authorities;

    // The current authority index
    uint public currentAuthorityIndex;

    // A mapping of addresses to their balances
    mapping(address => uint) public balances;

    // A reward for validating transactions (optional in PoA)
    uint public constant reward = 1 ether;

    // An event that is emitted when a transaction is validated
    event TransactionValidated(address indexed validator, address indexed sender, address indexed receiver, uint amount, string message, uint timestamp);

    // The constructor initializes the list of authorities
    constructor(address[] memory _authorities) {
        authorities = _authorities;
        currentAuthorityIndex = 0;
    }

    // A function that allows an authority to validate a transaction with a message
    function validateTransactionWithMessage(address sender, address receiver, uint amount, string memory message) public {
        // Ensure the caller is an authority
        require(msg.sender == authorities[currentAuthorityIndex], "You are not authorized to validate transactions.");

        // Transfer the reward to the authority
        balances[msg.sender] += reward;

        // Transfer the amount from sender to receiver
        require(balances[sender] >= amount, "Insufficient balance");
        balances[sender] -= amount;
        balances[receiver] += amount;

        // Emit an event to signify the transaction validation
        emit TransactionValidated(msg.sender, sender, receiver, amount, message, block.timestamp);

        // Move to the next authority in the list
        currentAuthorityIndex = (currentAuthorityIndex + 1) % authorities.length;
    }

    // A function that allows anyone to transfer their balance to another address
    function transfer(address to, uint amount) public {
        // The sender must have enough balance
        require(balances[msg.sender] >= amount, "Insufficient balance");

        // The balance is deducted from the sender and added to the receiver
        balances[msg.sender] -= amount;
        balances[to] += amount;
    }
}
