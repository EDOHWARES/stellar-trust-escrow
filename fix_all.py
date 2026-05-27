
import re

path = 'contracts/escrow_contract/tests/integration.rs'
with open(path, 'r') as f:
    content = f.read()

# Restore original minting amounts
content = re.sub(r'mint\(&t\.env, &t\.admin, &t\.token_id, &client_addr, (\d+) \+ 20_000_000\);', r'mint(&t.env, &t.admin, &t.token_id, &client_addr, \1 + 1000);', content)

# For test_full_escrow_lifecycle
content = content.replace("assert_eq!(balance(&t.env, &t.token_id, &client_addr), 0);", "assert_eq!(balance(&t.env, &t.token_id, &client_addr), 1000 - 60);")
content = content.replace("assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 1_000);", "assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 1_060);")

# For test_cancel_escrow_refunds_client
content = content.replace("assert_eq!(balance(&t.env, &t.token_id, &client_addr), 500);", "assert_eq!(balance(&t.env, &t.token_id, &client_addr), 500 + 1000 - 60);")

# For test_unauthorized_approve_rejected
content = content.replace("assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 200);", "assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 260);")

with open(path, 'w') as f:
    f.write(content)
