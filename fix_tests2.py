import re

path = 'contracts/escrow_contract/tests/integration.rs'
with open(path, 'r') as f:
    content = f.read()

# Specifically find create_escrow calls
# The last line of the call ends with `), &None, &None, &None,` or `), &Some(arbiter.clone()), &None, &None,`
content = re.sub(
    r'(&Some\(arbiter\.clone\(\)\),\s*&None,\s*&None)',
    r'\g<1>, &None, &stellar_trust_escrow_contract::MultisigConfig { approvers: soroban_sdk::vec![&t.env], weights: soroban_sdk::vec![&t.env], threshold: 0 }',
    content
)

with open(path, 'w') as f:
    f.write(content)
