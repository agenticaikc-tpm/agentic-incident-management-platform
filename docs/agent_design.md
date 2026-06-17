# Agent Design

## Agent Architecture

Each agent follows a consistent pattern:
- `run(state: dict) -> dict` — Main entry point, receives pipeline state, returns findings
- Agents are stateless — all context comes from the state dict
- All responses are simulated (no external LLM calls)

## Agent Descriptions

| Agent | Input | Output | Notes |
|:------|:------|:-------|:------|
| ApplicationAgent | application_id | config dict | Loads from YAML/JSON |
| HistoricalRCAAgent | incident description | similar incidents + pattern analysis | Mock knowledge base |
| CloudWatchAgent | application_id, config | error patterns + anomaly timeline | Mock log analysis |
| DBAgent | application_id, config | health metrics + slow queries + issues | Mock DB diagnostics |
| CorrelationAgent | all agent findings | ranked root cause hypotheses | Synthesizes all signals |
| IncidentCommanderAgent | correlation results | severity + response plan + summary | Decision maker |
| SlackAgent | coordinator decision | channel creation + notifications | Mock Slack |
| JiraAgent | coordinator decision | ticket creation | Mock Jira |
| OnCallAgent | coordinator decision | page notifications | Mock paging |
| MeetingAgent | coordinator decision | meeting schedule | Mock Teams |
| MoMAgent | war room state | meeting minutes | Post-meeting |
| ResolutionAgent | all findings | resolution plan + report | Fix proposal |
