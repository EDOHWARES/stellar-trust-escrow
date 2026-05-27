import re

path = 'contracts/escrow_contract/tests/integration.rs'
with open(path, 'r') as f:
    content = f.read()

# Add no_multisig helper
helper = """
fn no_multisig(env: &Env) -> stellar_trust_escrow_contract::MultisigConfig {
    stellar_trust_escrow_contract::MultisigConfig {
        approvers: soroban_sdk::vec![env],
        weights: soroban_sdk::vec![env],
        threshold: 0,
    }
}
"""
if "fn no_multisig" not in content:
    content = content.replace("fn setup() -> TestEnv {", helper + "\nfn setup() -> TestEnv {")

# Replace missing args in create_escrow
content = re.sub(
    r'(&Some\(arbiter\.clone\(\)\)|\&None),\s*&None,\s*&None',
    r'\g<1>, &None, &None, &None, &no_multisig(&t.env)',
    content
)

with open(path, 'w') as f:
    f.write(content)
