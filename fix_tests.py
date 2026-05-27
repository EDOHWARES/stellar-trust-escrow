import re

path = 'contracts/escrow_contract/tests/integration.rs'
with open(path, 'r') as f:
    content = f.read()

# Replace MilestoneStatus constants
content = content.replace('MilestoneStatus::Submitted', 'stellar_trust_escrow_contract::MS_SUBMITTED')
content = content.replace('MilestoneStatus::Rejected', 'stellar_trust_escrow_contract::MS_REJECTED')
content = content.replace('MilestoneStatus::Approved', 'stellar_trust_escrow_contract::MS_APPROVED')
content = content.replace('MilestoneStatus::Released', 'stellar_trust_escrow_contract::MS_RELEASED')

with open(path, 'w') as f:
    f.write(content)
