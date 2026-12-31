# Definitions

This folder holds the shared definitions the agent must use.

Start with `registry.json` for the executable registry. Read the matching file in `metrics/` when you want the human review copy. The validator checks that both sides carry the same metric names.

## How to change a definition

1. Open a pull request.
2. State the business reason in plain English.
3. Update the YAML file and `registry.json` together.
4. Update golden questions when expected answers change.
5. Get the metric owner to approve.

A definition change can move board numbers, forecast calls, and comp conversations. Treat it like code because the agent will treat it like law.

## Ambiguous words

Pipeline can mean created, qualified, or open. Win rate can mean deal count or dollars. ARR can mean ending, new, or net new.

When the difference matters, the agent should ask. When a team default exists, write the default here and make the agent state it in the answer.
