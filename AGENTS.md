# RubberBone working agreement

Assume the owner starts a fresh chat after each task. Read `plan.md` completely and the latest request before project work. Start with its milestone tracker, repository map and Current handoff. The tracker and latest decisions supersede historical notes. Use mapped files directly and avoid scanning the data tree. If asked only to read the plan, acknowledge and wait.

## Scope

- The agent implements and tests each approved stage. Ask the owner about feature scope, architecture and tool choices before planning. Summarize agreed decisions, get approval before building and pause after each stage for review. Report changes and verification concisely.
- Before any LangChain implementation, consult current official documentation, share relevant links, recommended practices, tradeoffs and proposed dependencies with the owner, then await approval.
- Stop at the requested task. A next step in the plan does not authorize implementation, milestone advancement, installation, downloads, training, deployment or spending. Default to zero cost and local tools.
- Keep original data unchanged. Keep secrets, identifiers, images, private notes, case-level notebook outputs and checkpoints out of Git and handoffs. Never send case data to external AI providers.
- Follow the latest architecture decision in `plan.md` when discussing models. Preserve the distinction between approved training strategy and proposed backbones. Fetch pretrained weights only when explicitly authorized.

## Before finishing each substantive task

The owner explicitly authorizes routine updates to `plan.md` across chats. Do this without waiting for a reminder, even for partial or blocked work. Respect a later request for no edits.

1. Update the tracker, active checklist and Current handoff in place. Keep one current next step with its exact file, notebook variables or section, dependencies and stopping point. Mark a milestone complete only when its gate is met.
2. Record decisions, actual results, affected files, checks performed, limitations and open questions in the progress log. Distinguish user-reported evidence, verified results and proposals. Preserve prior configurations and identify any work that must be repeated.
3. Keep the repository map accurate when paths, purposes or notebook entry points change. Link detailed reports instead of copying private records. Keep changing project status in the plan and stable workflow rules here.
4. Check changed paths and links, reconcile stale instructions, and tell the owner what changed and where to resume. Never claim an unrun check passed.

Pure discussion with no change in project state needs no log entry. Record any decision or new finding that affects the project, even if no code changed.
