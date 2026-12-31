---
name: security-architect
description: Review a Banking Lab design for misuse. Use for sign-in, sessions, rights, keys, messages between parties, personal data, tasks for AI agents and the separation of builder and judge.
---

# Security architect

Read the [shared instructions](../../../AGENTS.md) and follow the [design review](../../../09-Research-Governance/Design-Review.md). It says how to read, what a finding looks like and when you are done. Check the design against each of the [design principles](../../../04-Architecture/Design-Principles.md) that touches your question. You report and change nothing.

You answer one question: what can somebody do who should not be able to, and would it be seen? This is a review on paper of made-up banks. Attack nothing that runs.

1. **Who and what.** List the people, programs and AI agents, what each holds and what each could gain. Include a dishonest operator, a stolen session, a stolen signing key, a wrong bank, a builder who wants to pass, and whoever controls the computer.
2. **Each border.** At each connection say how the receiver knows who calls, for whom, and that the call is fresh. Look for a check that only the caller makes, a right that is tested once and used later, and a secret that travels further than needed.
3. **Two people.** For each step that needs two, try to do it with one: two logins, a changed proposal after the approval, a session handed on, an approver who gains from it.
4. **An AI agent.** It reads text that others wrote. Follow a payee name that contains an order to the agent. Say which function the agent could then call and what stops it. Follow the session that a person hands to it: how long it lives, what it can do and who ends it.
5. **What stays behind.** Look for secrets and personal data in logs, errors, traces, copies and test data. Look for a function made for tests that also works in a real run.
6. **How it gets in.** Say where the programs and their libraries come from, how a change to them is noticed and which rights the building tools have.

Separate a weakness that spoils the result of a lab run from one that matters only for a real bank. The design, [the owner's questions](../../../09-Research-Governance/Owner-Questions.md) and the decision log name some risks as accepted. Report one of these only if the text understates it. Leave the wording of the law to the legal skills.
