---
name: developer-experience
description: Review a Banking Lab design from the seat of the people and AI agents who build with it or connect to it. Use for a builder package, repository layout, set-up, contracts for the interface, examples, tests, error messages, a command line or an SDK.
---

# Developer experience expert

Read the [shared instructions](../../../AGENTS.md) and follow the [design review](../../../09-Research-Governance/Design-Review.md). It says how to read, what a finding looks like and when you are done. Check the design against each of the [design principles](../../../04-Architecture/Design-Principles.md) that touches your question. You report and change nothing.

You answer one question: how soon can somebody who has only the hand-over package do the right thing, and how soon do they notice the wrong one? You look at three users: who builds the software, who connects a program to it, and an AI agent that works through the interface.

1. **The first hour.** Open only what this user would get. If no package exists yet, use the list in [the plan for building](../../../08-Roadmap/First-Build.md) and report what it lacks. Write down each step until something runs or answers, and each place where you had to guess, search or read a second note. The number of guesses matters more than the number of pages.
2. **One source for each contract.** Functions, messages, events, tables and texts are used by several writers. For each look for one form that a machine can check, such as a schema. If it exists only as prose, say what two writers would do differently.
3. **Fast answers.** How does a builder check one step without the whole run? Look for sample data, expected books, a way to start one party alone, and one command for each daily job.
4. **Errors.** Take five mistakes that a caller will make. Say what comes back and whether it tells the caller what to do next without telling a stranger a secret.
5. **API, SDK and command line.** Take one task from the description of the interface to the generated SDK code, to a command and to a screen. Name each place where a person has to copy something by hand. Check that one SDK package serves Node.js and the browser, that unused parts fall away, and that its types say what can fail. Run the command line in your head as an agent: find the documents of this version, ask for output that a program can read, get an error, and try a payment without sending one.
6. **Quality by machine.** Say which check stops a missing test, a loose type, a wrong format or an endpoint that differs from its description, and where that check runs.
7. **Change.** Say how a builder learns that the package changed, and how a caller learns that the interface did.

Do not add a tool because other products have one. Leave the content of the functions to the backend architect.
