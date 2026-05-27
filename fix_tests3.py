import re

path = 'contracts/escrow_contract/tests/integration.rs'
with open(path, 'r') as f:
    content = f.read()

content = content.replace('soroban_sdk::vec![&t.env]', 'soroban_sdk::Vec::new(&t.env)')

with open(path, 'w') as f:
    f.write(content)
