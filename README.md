# Codex Subculture

Give a capable model the architecture and code review, and delegate bounded implementation work to a lower-cost agent. Each new worker starts in a fresh chat with a self-contained contract that carries the relevant project context, decisions, and acceptance criteria.

![One curator exchanges implementation contracts and reports with separate workers](assets/codex-subculture-hero.png)

## Choose a workflow

| Skill | Where the worker runs | How the handoff works |
| --- | --- | --- |
| [Subculture](skills/subculture/SKILL.md) | A separate, visible Codex app chat | The curator creates the worker chat with the model and reasoning settings you specify. The worker sends blockers and its final report back to the curator. |
| [Subculture Bridge](skills/subculture-bridge/SKILL.md) | Another coding-agent harness of your choice | You paste the curator’s contract into the worker chat and copy the worker’s blocker or final report back. |

In both workflows, the curator owns the plan, architecture, review, and integration. The worker implements the agreed scope and returns the changes and evidence for review.

Bridge is useful when you have spare quota in another coding tool and want to use it for one implementation task while keeping the project’s planning and review in your main chat. Install Bridge on the curator side. The external worker needs the pasted contract and access to the assigned code. The curator needs to see the resulting diff, either in a shared checkout or through an agreed transfer.

## Install

In Codex, ask the skill installer for either package, or name both to install them together.

```text
Use $skill-installer to install skills/subculture and skills/subculture-bridge
from FixAdmin/codex-subculture.
```

From a local clone, you can also copy either complete package directory into your Codex skills directory. Install the whole folder so its reference files are available.

## Run a task

- In your main Codex app chat, say `Use $subculture for this change. Use <model> for implementation.` The Codex app environment must support creating separate tasks and passing messages between them. The worker uses the normal task creation settings if you omit the model.
- For Bridge, say `Use $subculture-bridge for this change.` Paste the `COPY TO EXTERNAL WORKER` block into a fresh chat in your chosen coding tool. Return the complete report to the curator. If the curator requests a correction, send it to the chat named in the contract.

The extra handoff and review take time. This workflow is most useful when there is enough implementation work to delegate after the curator has settled the important decisions.

## Validate the packages

```bash
python scripts/validate_skill.py
python scripts/validate_bridge_skill.py
python -m unittest discover -s scripts -p 'test_*.py'
```

## License

[MIT](LICENSE)
