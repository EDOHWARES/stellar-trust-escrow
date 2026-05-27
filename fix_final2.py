import re

path = 'contracts/escrow_contract/tests/integration.rs'
with open(path, 'r') as f:
    content = f.read()

# Fix minting amounts to be + 30 (for 1 escrow creation)
content = re.sub(r'mint\(&t\.env, &t\.admin, &t\.token_id, &client_addr, (\d+) \+ 60\);', r'mint(&t.env, &t.admin, &t.token_id, &client_addr, \1 + 30);', content)
content = content.replace("mint(&t.env, &t.admin, &t.token_id, &client_addr, 1_060);", "mint(&t.env, &t.admin, &t.token_id, &client_addr, 1_030);")

# test_full_escrow_lifecycle
content = content.replace("assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 1_060);", "assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 1_030);")
content = content.replace("assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 60);", "assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 30);")

# test_unauthorized_approve_rejected
content = content.replace("assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 260);", "assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 230);")

with open(path, 'w') as f:
    f.write(content)
