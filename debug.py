import re

path = 'contracts/escrow_contract/src/lib.rs'
with open(path, 'r') as f:
    content = f.read()

# Add println to cancel_escrow
content = content.replace(
    "pub fn cancel_escrow(env: Env, caller: Address, escrow_id: u64) -> Result<(), EscrowError> {",
    "pub fn cancel_escrow(env: Env, caller: Address, escrow_id: u64) -> Result<(), EscrowError> {\n        std::println!(\"DEBUG cancel_escrow start\");"
)
content = content.replace(
    "let mut meta = ContractStorage::load_escrow_meta_with_rent(&env, escrow_id)?;",
    "std::println!(\"DEBUG before load_escrow_meta_with_rent\");\n        let mut meta = ContractStorage::load_escrow_meta_with_rent(&env, escrow_id)?;\n        std::println!(\"DEBUG after load_escrow_meta_with_rent\");"
)
content = content.replace(
    "let has_progress = ContractStorage::load_all_milestones(&env, escrow_id)",
    "std::println!(\"DEBUG before load_all_milestones\");\n        let has_progress = ContractStorage::load_all_milestones(&env, escrow_id)"
)
content = content.replace(
    "events::emit_escrow_cancelled(&env, escrow_id);",
    "std::println!(\"DEBUG before refund transfer\");\n        events::emit_escrow_cancelled(&env, escrow_id);"
)

with open(path, 'w') as f:
    f.write(content)
