# RigorMed hosted research MCP

The hosted endpoint is `https://rigormed.com/mcp/research`. The service requires OAuth in a compatible client. Review [the public resource discovery document](https://rigormed.com/.well-known/oauth-protected-resource/mcp/research) for the authorization server and scopes.

## Codex

```sh
codex mcp add rigormed-research --url https://rigormed.com/mcp/research
codex mcp login rigormed-research
codex mcp list
```

Follow the browser authorization flow for your account. Check the account and tools before starting a task. These commands configure your Codex client.

## Clients that support remote MCP with OAuth

Use the same HTTPS endpoint and complete authorization in the client. See the [RigorMed connector listing and tool descriptions](https://glama.ai/mcp/connectors/com.rigormed/rigor-med-research-mcp). Available tasks depend on the connected account and service capabilities. Hosted tasks use RigorMed's account and credit rules.

Start with `get_account_status` and `list_research_models`. The service supports reviewing research questions and retrieving task status or artifacts, and has a separate attachment preparation/upload/task flow. Use the tool descriptions your client discovers for the exact inputs.

The [NHANES reproduction](../examples/nhanes/README.md) runs locally with public-source endpoints and the repository's analysis code. The hosted service has its own supported research domains and service terms.
