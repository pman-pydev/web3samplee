import json
import time

from web3 import Web3

xos_rpc = 'https://testnet-rpc.x.ink/'
pharos_rpc = 'https://testnet.dplabs-internal.com'
rise_rpc = 'https://testnet.riselabs.xyz/'
monad_rpc = 'https://testnet-rpc.monad.xyz'
mega_rpc = 'https://carrot.megaeth.com/rpc'
zeroG_rpc = 'https://evmrpc-testnet.0g.ai/'
goKite_rpc = 'https://rpc-testnet.gokite.ai'
inj_rpc = 'https://k8s.testnet.json-rpc.injective.network/'

xos_chain_id = 1267
pharos_chain_id = 688688
rise_chain_id = 11155931
monad_chain_id = 10143
mega_chain_id = 6342
zeroG_chain_id = 16601
goKite_chain_id = 2368
inj_chain_id = 1439

######################################
account_from_1 = '0x7377e21CC8a4f4b413E77a18a704380fB37Ed80f'
private_key_1 = '0xd85219ef79e796ef72daf9ddf9cb1f7e25ee323867baa22b9a53c892c0ba4593'

account_from_2 = '0xd0C57a1bc1f291d2c2Fef2bf70D48A7F5a9aD00D'
private_key_2 = '0xfb8a3d131a94fd08fd009deae256970b2c44ebcc2fe8b42f274d811fe83e09e3'

account_from_3 = '0x26ECE12FFad15B47a8484Eb6aD513EebaAf19bbB'
private_key_3 = '0x1eedf6abdff452beb2a51ed54649318241beb822365dd6868e51be1cb48ff932'

#######################################
sender_address = account_from_1
private_key = private_key_1

chains = [
    {'chain_id': inj_chain_id, 'rpc': inj_rpc},
    # {'chain_id': xos_chain_id, 'rpc': xos_rpc},
    # {'chain_id': pharos_chain_id, 'rpc': pharos_rpc},
    # {'chain_id': mega_chain_id, 'rpc': mega_rpc},
    # {'chain_id': monad_chain_id, 'rpc': monad_rpc},
    # {'chain_id': zeroG_chain_id, 'rpc': zeroG_rpc},
    # {'chain_id': rise_chain_id, 'rpc': rise_rpc},
    # {'chain_id': goKite_chain_id, 'rpc': goKite_rpc},
]

for chain in chains:
    w3 = Web3(Web3.HTTPProvider(chain['rpc']))

    if not w3.is_connected():
        raise Exception("Failed to connect to node")
        exit()

    for i in range(1):
        with open(f'INJTokenContract.json') as f:
            contract_data = json.load(f)

        # Create contract instance
        contract = w3.eth.contract(abi=contract_data['abi'], bytecode=contract_data['bytecode'])

        # Build transaction
        construct_txn = contract.constructor(sender_address,sender_address,sender_address,sender_address).build_transaction({
            'from': w3.to_checksum_address(sender_address),
            'nonce': w3.eth.get_transaction_count(w3.to_checksum_address(sender_address)),
            'gas': 1300000,
            'gasPrice': w3.eth.gas_price,
            'chainId': chain['chain_id']
        })

        # Sign and send transaction
        signed_txn = w3.eth.account.sign_transaction(construct_txn, private_key=private_key)
        tx_hash = w3.eth.send_raw_transaction(signed_txn.raw_transaction)
        tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
        print(f"deployed at: {tx_receipt['contractAddress']}, in chain {chain['rpc']} with status {tx_receipt['status']}")
        time.sleep(1)
