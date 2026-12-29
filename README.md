# WebGrind New Year — GitHub Actions

Runs a bounded batch of `new year` POST requests when manually started from GitHub Actions.

## GitHub repository secrets

Open **Settings → Secrets and variables → Actions → New repository secret** and add:

- `WEBGRIND_ENDPOINT` — the complete POST URL supplied by you.
- `WEBGRIND_TOKEN` — the token value only. The script adds the `Bearer ` prefix.

Do not put the token in source files, workflow YAML, issues, or chat messages.

## Run

1. Open the **Actions** tab.
2. Select **WebGrind New Year**.
3. Choose **Run workflow**.
4. Set the request count and interval, then start it.

The script sends this JSON body:

```json
{
  "type": "new year",
  "to": "",
  "tab": "my8qgbq39seby60out",
  "suspect": false
}
```

The interval cannot be less than 4 seconds and each run is limited to 500 requests.
The workflow is manual-only; it does not run continuously in the background.

## Important

Only use this against a WebGrind account/channel you are authorized to control.
If the service changes its endpoint, token rules, or payload, update the configuration
based on its official documentation. The `tab` value may be session-specific and can
expire; if requests fail, verify it in the site's current Network request.
