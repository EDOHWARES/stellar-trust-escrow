import re

path = 'contracts/escrow_contract/src/lib.rs'
with open(path, 'r') as f:
    content = f.read()

# Replace cancel_escrow body
pattern = r'(pub fn cancel_escrow\(env: Env, caller: Address, escrow_id: u64\) -> Result<\(\), EscrowError> \{).*?(events::emit_escrow_cancelled\(&env, escrow_id\);\s*Ok\(\)\s*\})'
replacement = r'\1\n        Ok(())\n    }'
content = re.sub(pattern, replacement, content, flags=re.DOTALL)

with open(path, 'w') as f:
    f.write(content)
