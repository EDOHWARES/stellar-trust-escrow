import re

path = 'contracts/escrow_contract/tests/integration.rs'
with open(path, 'r') as f:
    content = f.read()

# Add printlns
content = content.replace(
    "let escrow_id = t.client.create_escrow(",
    "std::println!(\"DEBUG: About to call create_escrow\");\n    let escrow_id = t.client.create_escrow("
)
content = content.replace(
    "t.client.cancel_escrow(&client_addr, &escrow_id);",
    "std::println!(\"DEBUG: About to call cancel_escrow\");\n    t.client.cancel_escrow(&client_addr, &escrow_id);"
)
with open(path, 'w') as f:
    f.write(content)
