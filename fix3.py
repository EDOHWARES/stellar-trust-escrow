import re
path = 'contracts/escrow_contract/tests/integration.rs'
with open(path, 'r') as f:
    content = f.read()

helper = """
fn no_multisig(env: &Env) -> stellar_trust_escrow_contract::MultisigConfig {
    stellar_trust_escrow_contract::MultisigConfig {
        approvers: soroban_sdk::vec![env],
        weights: soroban_sdk::vec![env],
        threshold: 0,
    }
}
"""
content = content.replace("fn setup() -> TestEnv {", helper + "\nfn setup() -> TestEnv {")
content = content.replace("&hash(&t.env, 1), &None, &None, &None,", "&hash(&t.env, 1), &None, &None, &None, &None, &no_multisig(&t.env),")
content = content.replace("&hash(&t.env, 10), &Some(arbiter.clone()), &None, &None,", "&hash(&t.env, 10), &Some(arbiter.clone()), &None, &None, &None, &no_multisig(&t.env),")
content = content.replace("&hash(&t.env, 20), &None, &None, &None,", "&hash(&t.env, 20), &None, &None, &None, &None, &no_multisig(&t.env),")
content = content.replace("&hash(&t.env, 30), &None, &None, &None,", "&hash(&t.env, 30), &None, &None, &None, &None, &no_multisig(&t.env),")
content = content.replace("&hash(&t.env, 40), &None, &None, &None,", "&hash(&t.env, 40), &None, &None, &None, &None, &no_multisig(&t.env),")
content = content.replace("&hash(&t.env, 50), &None, &None, &None,", "&hash(&t.env, 50), &None, &None, &None, &None, &no_multisig(&t.env),")
content = content.replace("&hash(&t.env, 60), &None, &None, &None,", "&hash(&t.env, 60), &None, &None, &None, &None, &no_multisig(&t.env),")

with open(path, 'w') as f:
    f.write(content)
