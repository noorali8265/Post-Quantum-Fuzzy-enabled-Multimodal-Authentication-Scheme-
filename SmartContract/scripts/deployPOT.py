# Import the contract from the contracts folder
from brownie import ProofOfTime, accounts


# Define a main function that will be executed by Brownie
def main():
    # Load the account that will be used for deployment
    # You can use accounts[0] for the default local account
    # Or you can use accounts.load('name') for a saved account
    account = accounts[0]

    # Deploy the contract with the specified arguments
    # The 'from' keyword specifies the account that pays for the deployment
    contract = ProofOfTime.deploy({'from': account})

    # Print the contract address
    print(f"Contract deployed at {contract.address}")
