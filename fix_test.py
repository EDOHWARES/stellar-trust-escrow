import re

path = 'contracts/escrow_contract/tests/integration.rs'
with open(path, 'r') as f:
    content = f.read()

# Fix test_full_escrow_lifecycle minting
content = content.replace("mint(&t.env, &t.admin, &t.token_id, &client_addr, 1_000);", "mint(&t.env, &t.admin, &t.token_id, &client_addr, 1_060);")

with open(path, 'w') as f:
    f.write(content)
