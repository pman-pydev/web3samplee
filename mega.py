import datetime
import json
import threading

from web3 import Web3

w3 = Web3(Web3.HTTPProvider('https://carrot.megaeth.com/rpc'))
chain_id = 6342
if not w3.is_connected():
    raise Exception("Failed to connect to Ethereum node")

#############################################
account_from_1 = '0x7377e21CC8a4f4b413E77a18a704380fB37Ed80f'
private_Key_1 = '0xd85219ef79e796ef72daf9ddf9cb1f7e25ee323867baa22b9a53c892c0ba4593'

account_from_2 = '0xd0C57a1bc1f291d2c2Fef2bf70D48A7F5a9aD00D'
private_Key_2 = '0xfb8a3d131a94fd08fd009deae256970b2c44ebcc2fe8b42f274d811fe83e09e3'
#############################################

gte_contract_addr = '0xa6b579684e943f7d00d616a48cf99b5147fc57a5'
bronto_contract_addr = '0xc063017b825091798e60e776be426c54c10cee0c'


gte_ABI = json.loads('''[
  {
    "type": "function",
    "selector": "0xe8e33700",
    "sig": "addLiquidity(address,address,uint256,uint256,uint256,uint256,address,uint256)",
    "name": "addLiquidity",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "address"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xf305d719",
    "sig": "addLiquidityETH(address,uint256,uint256,uint256,address,uint256)",
    "name": "addLiquidityETH",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xfb3bdb41",
    "sig": "swapETHForExactTokens(uint256,address[],address,uint256)",
    "name": "swapETHForExactTokens",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "address[]"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xc45a0155",
    "sig": "factory()",
    "name": "factory",
    "stateMutability": "nonpayable",
    "inputs": []
  },
  {
    "type": "function",
    "selector": "0xd06ca61f",
    "sig": "getAmountsOut(uint256,address[])",
    "name": "getAmountsOut",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "address[]"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xded9382a",
    "sig": "removeLiquidityETHWithPermit(address,uint256,uint256,uint256,address,uint256,bool,uint8,bytes32,bytes32)",
    "name": "removeLiquidityETHWithPermit",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "bool"
      },
      {
        "type": "uint8"
      },
      {
        "type": "bytes32"
      },
      {
        "type": "bytes32"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xaf2979eb",
    "sig": "removeLiquidityETHSupportingFeeOnTransferTokens(address,uint256,uint256,uint256,address,uint256)",
    "name": "removeLiquidityETHSupportingFeeOnTransferTokens",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xb6f9de95",
    "sig": "swapExactETHForTokensSupportingFeeOnTransferTokens(uint256,address[],address,uint256)",
    "name": "swapExactETHForTokensSupportingFeeOnTransferTokens",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "address[]"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xbaa2abde",
    "sig": "removeLiquidity(address,address,uint256,uint256,uint256,address,uint256)",
    "name": "removeLiquidity",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "address"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x8803dbee",
    "sig": "swapTokensForExactTokens(uint256,uint256,address[],address,uint256)",
    "name": "swapTokensForExactTokens",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address[]"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xad5c4648",
    "sig": "WETH()",
    "name": "WETH",
    "stateMutability": "nonpayable",
    "inputs": []
  },
  {
    "type": "function",
    "selector": "0xad615dec",
    "sig": "quote(uint256,uint256,uint256)",
    "name": "quote",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x791ac947",
    "sig": "swapExactTokensForETHSupportingFeeOnTransferTokens(uint256,uint256,address[],address,uint256)",
    "name": "swapExactTokensForETHSupportingFeeOnTransferTokens",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address[]"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x7ff36ab5",
    "sig": "swapExactETHForTokens(uint256,address[],address,uint256)",
    "name": "swapExactETHForTokens",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "address[]"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x85f8c259",
    "sig": "getAmountIn(uint256,uint256,uint256)",
    "name": "getAmountIn",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      }
    ],
    "sigAlts": [
      "showMySkillLevel(address)"
    ]
  },
  {
    "type": "function",
    "selector": "0x4a25d94a",
    "sig": "swapTokensForExactETH(uint256,uint256,address[],address,uint256)",
    "name": "swapTokensForExactETH",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address[]"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x5b0d5984",
    "sig": "removeLiquidityETHWithPermitSupportingFeeOnTransferTokens(address,uint256,uint256,uint256,address,uint256,bool,uint8,bytes32,bytes32)",
    "name": "removeLiquidityETHWithPermitSupportingFeeOnTransferTokens",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "bool"
      },
      {
        "type": "uint8"
      },
      {
        "type": "bytes32"
      },
      {
        "type": "bytes32"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x5c11d795",
    "sig": "swapExactTokensForTokensSupportingFeeOnTransferTokens(uint256,uint256,address[],address,uint256)",
    "name": "swapExactTokensForTokensSupportingFeeOnTransferTokens",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address[]"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x1f00ca74",
    "sig": "getAmountsIn(uint256,address[])",
    "name": "getAmountsIn",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "address[]"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x2195995c",
    "sig": "removeLiquidityWithPermit(address,address,uint256,uint256,uint256,address,uint256,bool,uint8,bytes32,bytes32)",
    "name": "removeLiquidityWithPermit",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "address"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "bool"
      },
      {
        "type": "uint8"
      },
      {
        "type": "bytes32"
      },
      {
        "type": "bytes32"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x38ed1739",
    "sig": "swapExactTokensForTokens(uint256,uint256,address[],address,uint256)",
    "name": "swapExactTokensForTokens",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address[]"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x02751cec",
    "sig": "removeLiquidityETH(address,uint256,uint256,uint256,address,uint256)",
    "name": "removeLiquidityETH",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x054d50d4",
    "sig": "getAmountOut(uint256,uint256,uint256)",
    "name": "getAmountOut",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x18cbafe5",
    "sig": "swapExactTokensForETH(uint256,uint256,address[],address,uint256)",
    "name": "swapExactTokensForETH",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address[]"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      }
    ]
  }
]
''')
bronto_ABI = json.loads('''[
  {
    "type": "function",
    "selector": "0xdf2ab5bb",
    "sig": "sweepToken(address,uint256,address)",
    "name": "sweepToken",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xe0e189a0",
    "sig": "sweepTokenWithFee(address,uint256,address,uint256,address)",
    "name": "sweepTokenWithFee",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xf28c0498",
    "sig": "exactOutput((bytes,address,uint256,uint256,uint256))",
    "name": "exactOutput",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "tuple",
        "components": [
          {
            "type": "bytes"
          },
          {
            "type": "address"
          },
          {
            "type": "uint256"
          },
          {
            "type": "uint256"
          },
          {
            "type": "uint256"
          }
        ]
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xf3995c67",
    "sig": "selfPermit(address,uint256,uint256,uint8,bytes32,bytes32)",
    "name": "selfPermit",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint8"
      },
      {
        "type": "bytes32"
      },
      {
        "type": "bytes32"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xfa461e33",
    "sig": "uniswapV3SwapCallback(int256,int256,bytes)",
    "name": "uniswapV3SwapCallback",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "int256"
      },
      {
        "type": "int256"
      },
      {
        "type": "bytes"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xc04b8d59",
    "sig": "exactInput((bytes,address,uint256,uint256,uint256))",
    "name": "exactInput",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "tuple",
        "components": [
          {
            "type": "bytes"
          },
          {
            "type": "address"
          },
          {
            "type": "uint256"
          },
          {
            "type": "uint256"
          },
          {
            "type": "uint256"
          }
        ]
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xc2e3140a",
    "sig": "selfPermitIfNecessary(address,uint256,uint256,uint8,bytes32,bytes32)",
    "name": "selfPermitIfNecessary",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint8"
      },
      {
        "type": "bytes32"
      },
      {
        "type": "bytes32"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xc45a0155",
    "sig": "factory()",
    "name": "factory",
    "stateMutability": "nonpayable",
    "inputs": []
  },
  {
    "type": "function",
    "selector": "0xc714e838",
    "sig": "exactOutputSingle((address,address,int24,address,uint256,uint256,uint256,uint160))",
    "name": "exactOutputSingle",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "tuple",
        "components": [
          {
            "type": "address"
          },
          {
            "type": "address"
          },
          {
            "type": "int24"
          },
          {
            "type": "address"
          },
          {
            "type": "uint256"
          },
          {
            "type": "uint256"
          },
          {
            "type": "uint256"
          },
          {
            "type": "uint160"
          }
        ]
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x9b2c0a37",
    "sig": "unwrapWETH9WithFee(uint256,address,uint256,address)",
    "name": "unwrapWETH9WithFee",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "address"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xa026383e",
    "sig": "exactInputSingle((address,address,int24,address,uint256,uint256,uint256,uint160))",
    "name": "exactInputSingle",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "tuple",
        "components": [
          {
            "type": "address"
          },
          {
            "type": "address"
          },
          {
            "type": "int24"
          },
          {
            "type": "address"
          },
          {
            "type": "uint256"
          },
          {
            "type": "uint256"
          },
          {
            "type": "uint256"
          },
          {
            "type": "uint160"
          }
        ]
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xa4a78f0c",
    "sig": "selfPermitAllowedIfNecessary(address,uint256,uint256,uint8,bytes32,bytes32)",
    "name": "selfPermitAllowedIfNecessary",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint8"
      },
      {
        "type": "bytes32"
      },
      {
        "type": "bytes32"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0xac9650d8",
    "sig": "multicall(bytes[])",
    "name": "multicall",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "bytes[]"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x12210e8a",
    "sig": "refundETH()",
    "name": "refundETH",
    "stateMutability": "nonpayable",
    "inputs": []
  },
  {
    "type": "function",
    "selector": "0x4659a494",
    "sig": "selfPermitAllowed(address,uint256,uint256,uint8,bytes32,bytes32)",
    "name": "selfPermitAllowed",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "address"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint256"
      },
      {
        "type": "uint8"
      },
      {
        "type": "bytes32"
      },
      {
        "type": "bytes32"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x49404b7c",
    "sig": "unwrapWETH9(uint256,address)",
    "name": "unwrapWETH9",
    "stateMutability": "nonpayable",
    "inputs": [
      {
        "type": "uint256"
      },
      {
        "type": "address"
      }
    ]
  },
  {
    "type": "function",
    "selector": "0x4aa4a4fc",
    "sig": "WETH9()",
    "name": "WETH9",
    "stateMutability": "nonpayable",
    "inputs": []
  }
]
''')

# gte dex
gte_contract = w3.eth.contract(address=Web3.to_checksum_address(gte_contract_addr), abi=gte_ABI)

# bronto dex
bronto_contract = w3.eth.contract(address=Web3.to_checksum_address(bronto_contract_addr), abi=bronto_ABI)


# KZUKI -> ETH
def build_gte_swap_tx(account_from, private_key, thread_name):
    for i in range(85):
        try:
            swap_tx = (gte_contract.functions.swapExactTokensForETH(
                w3.to_wei(5, 'ether'),
                w3.to_wei(0.0000031, 'ether'),
                [
                    (w3.to_checksum_address('0x6c87dce32fF423ccb48fc2CBc7546E6232b04552')),
                    (w3.to_checksum_address('0x776401b9BC8aAe31A685731B7147D4445fD9FB19'))
                ],
                w3.to_checksum_address(account_from),
                int(datetime.datetime.now().timestamp()) + 360000)
            .build_transaction({
                'from': account_from,
                'nonce': w3.eth.get_transaction_count(w3.to_checksum_address(account_from)),
                'gas': 380000,
                'gasPrice': w3.eth.gas_price,
                'chainId': chain_id
            }))

            tx_create = w3.eth.account.sign_transaction(swap_tx, private_key)
            tx_hash = w3.eth.send_raw_transaction(tx_create.raw_transaction)
            tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

            print(w3.to_hex(tx_hash))
            print(w3.eth.get_transaction_count(w3.to_checksum_address(account_from)), tx_receipt['status'])
            print(f'{thread_name} iteration, {i + 1}')
            print('*' * 30)
        except Exception as e:
            print(e)


# Bronto -> ETH
def build_bronto_swap_tx(account_from, private_key, thread_name):
    for i in range(65):
        try:
            swap_tx = (bronto_contract.functions.exactInput((
                w3.to_bytes(0x9a9b33227fa5d386987a5892a7f0b730c9ba3e220000c84eb2bd7bee16f38b1f4a0a5796fffd028b6040e9),
                w3.to_checksum_address(account_from),
                int(datetime.datetime.now().timestamp()) + 60000,
                w3.to_wei(0.001, 'ether'),
                w3.to_wei(0.000026, 'ether'),
            ))
            .build_transaction({
                'from': account_from,
                'nonce': w3.eth.get_transaction_count(w3.to_checksum_address(account_from)),
                'gas': 380000,
                'gasPrice': w3.eth.gas_price,
                'chainId': chain_id
            }))

            tx_create = w3.eth.account.sign_transaction(swap_tx, private_key)
            tx_hash = w3.eth.send_raw_transaction(tx_create.raw_transaction)
            tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

            print(w3.to_hex(tx_hash))
            print(w3.eth.get_transaction_count(w3.to_checksum_address(account_from)), tx_receipt['status'])
            print(f'{thread_name} iteration, {i + 1}')
            print('*' * 30)
        except Exception as e:
            print(e)


t1 = threading.Thread(target=build_gte_swap_tx, args=(account_from_1, private_Key_1, 'thread-1'))
t2 = threading.Thread(target=build_gte_swap_tx, args=(account_from_2, private_Key_2, 'thread-2'))

t1.start()
t2.start()

t1.join()
t2.join()
