import re

path = 'contracts/escrow_contract/tests/integration.rs'
with open(path, 'r') as f:
    content = f.read()

content = content.replace(
    "let m0 = t.client.add_milestone(",
    "let state = t.client.get_escrow(&escrow_id);\n    std::println!(\"DEBUG: total_amount = {}, allocated_amount = {}\", state.total_amount, state.allocated_amount);\n    let m0 = t.client.add_milestone("
)

with open(path, 'w') as f:
    f.write(content)
