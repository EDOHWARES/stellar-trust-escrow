import re

path = 'contracts/escrow_contract/tests/integration.rs'
with open(path, 'r') as f:
    content = f.read()

# Change + 1000 back to + 60
content = re.sub(r'mint\(&t\.env, &t\.admin, &t\.token_id, &client_addr, (\d+) \+ 1000\);', r'mint(&t.env, &t.admin, &t.token_id, &client_addr, \1 + 60);', content)

# test_full_escrow_lifecycle
content = content.replace("assert_eq!(balance(&t.env, &t.token_id, &client_addr), 1000 - 60);", "assert_eq!(balance(&t.env, &t.token_id, &client_addr), 0);")
content = content.replace("assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 1_060);", "assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 1_060);")
content = content.replace("assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 0);", "assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 60);")

# test_dispute_and_arbiter_resolution
content = content.replace("assert_eq!(balance(&t.env, &t.token_id, &client_addr), 200);", "assert_eq!(balance(&t.env, &t.token_id, &client_addr), 200);") # 0 + 200
content = content.replace("assert_eq!(balance(&t.env, &t.token_id, &freelancer), 300);", "assert_eq!(balance(&t.env, &t.token_id, &freelancer), 300);")

# test_unauthorized_approve_rejected
content = content.replace("assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 260);", "assert_eq!(balance(&t.env, &t.token_id, &t.contract_id), 260);")

# test_cancel_escrow_refunds_client
content = content.replace("assert_eq!(balance(&t.env, &t.token_id, &client_addr), 500 + 1000 - 60);", "assert_eq!(balance(&t.env, &t.token_id, &client_addr), 500);")

with open(path, 'w') as f:
    f.write(content)
