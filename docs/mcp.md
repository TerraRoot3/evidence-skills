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

Use your client's live tool list for the exact inputs. Start with `get_account_status` to check the connected account and available credits. Call `list_research_models` if the user asks to see or select a model. The service has a separate preparation and upload flow for research tasks that use attachments. When resuming a task, query its existing `task_id` with `get_research_review`.

## Delivering task files

1. Read the official deliverables from `get_research_review.artifacts` when the task reaches a terminal state. Keep the task ID, artifact ID, filename and expected `size_bytes` together.
2. Save the original UTF-8 `content_text` when available or download the file using the signed `download_url`. Use `get_research_artifact` with the same task and artifact IDs when the download link is missing or expired.
3. Confirm that the complete saved file matches `size_bytes`, then call `acknowledge_research_artifact` with `task_id`, `artifact_id`, `size_bytes` and `transfer`. Use `download` for a file fetched from the signed URL or `inline_save` for original bytes saved from `content_text`. If the client can only share a link, include its expiration and acknowledge the transfer after the file is saved.

The [NHANES reproduction](../examples/nhanes/README.md) runs locally with public-source endpoints and the repository's analysis code. The hosted service has its own supported research domains and service terms.
