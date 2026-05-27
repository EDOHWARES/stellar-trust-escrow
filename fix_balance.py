import re

path = 'contracts/escrow_contract/tests/integration.rs'
with open(path, 'r') as f:
    content = f.read()

# Replace minting
content = re.sub(r'mint\(&t\.env, &t\.admin, &t\.token_id, &client_addr, (\d+)\);', r'mint(&t.env, &t.admin, &t.token_id, &client_addr, \1 + 20_000_000);', content)

with open(path, 'w') as f:
    f.write(content)
