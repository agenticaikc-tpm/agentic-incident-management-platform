# API Design

## Base URL
`http://localhost:8001`

## Endpoints

### Incidents
| Method | Endpoint | Description |
|:-------|:---------|:------------|
| POST | `/api/incidents/trigger` | Trigger new incident workflow |
| GET | `/api/incidents` | List all incidents |
| GET | `/api/incidents/{id}` | Get incident details |
| PUT | `/api/incidents/{id}/status` | Update incident status |
| GET | `/api/incidents/{id}/workflow` | Get workflow state |
| GET | `/api/incidents/{id}/timeline` | Get pipeline timeline |

### Applications
| Method | Endpoint | Description |
|:-------|:---------|:------------|
| GET | `/api/applications` | List registered apps |
| GET | `/api/applications/{id}` | Get app config |
| POST | `/api/applications/{id}/health` | Trigger health check |

### Jira
| GET | `/api/jira/tickets` | List tickets |
| GET | `/api/jira/tickets/{key}` | Get ticket |

### Slack
| GET | `/api/slack/channels` | List channels |
| GET | `/api/slack/channels/{ch}/messages` | Get messages |

### Meetings
| GET | `/api/meetings` | List meetings |

### Reports
| GET | `/api/reports/incident/{id}` | Get incident report |
| GET | `/api/reports/executive` | Get executive summary |

## Trigger Incident Request
```json
{
  "application_id": "cloudshop",
  "title": "Payment Gateway Timeout",
  "description": "Payment service timing out for all transactions",
  "severity_hint": "P1"
}
```
