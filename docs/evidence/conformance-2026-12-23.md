# Official Stage 1 conformance check, 23 Dec 2026

Script: `node conformance/check_site.mjs <site>` from cognizant-ai-labs/agentic-web at commit `1dea725` (the script the judges run for Stage 1). No model key was set, so the check skipped its one real model request.

## https://emilhuseyn.github.io/cognizant-agentic-web/

```text
PASS    S1 site.url: The URL leads to a published agent-manifest.json (§3.2, §3.3)
PASS    S2 site.https: The site uses HTTPS (§3.2, §3.3)
PASS    M1 manifest.read: agent-manifest.json is a public JSON object (§3.3)
PASS    M2 manifest.cors: Other sites can read agent-manifest.json (CORS) (§3.2, §3.3)
PASS    M3 manifest.networks: The manifest lists each network's name, front_man and hocon (§3.3)
PASS    M4 manifest.router: The manifest names a default or BYOK LLM router (§3.3, §4)
PASS    M5 manifest.peer_policy: The manifest states a peer policy (§3.3)
PASS    L1 links.read: links.json, when published, is public JSON (§3.3)
PASS    N1 network.read: The network file is public (§3.3)
PASS    N2 network.cors: Other sites can read the network file (CORS) (§3.2, §3.3)
PASS    N3 network.parse: The network file is a JSON or HOCON object (§2, §3.3)
PASS    N4 network.data_only: The network is resolved data (§2, §2.2)
PASS    N5 network.agents: The network has one or more agents with unique names (§2.1, §6)
PASS    N6 network.front_agent: The manifest's front_man is an agent in the network (§1.2, §3.1, §3.3)
PASS    N7 network.model: At least one agent has instructions (§2.1, §6)
PASS    N8 network.references: Every tool an agent lists can be found (§2.1, §3.1)
PASS    N9 network.peers: Partner network URLs use HTTPS and end in a network name (§3.2)
PASS    N10 network.grounded: The site offers a grounded capability: MCP, a site action, or a coded or toolbox tool (§6)
PASS    N11 network.private_context: Private-context allow rules name their fields (§2.1, §3.2, §5)
PASS    N12 network.coded_tools: Coded tools come with a declared bundle (§2.2, §5)
PASS    F1 files.secrets: No API key in the public files (§4)
PASS    R1 runtime.reference: How the reference runtime would run the network (not a spec rule)
PASS    P1 page.runs: The page runs its published network on a model (§3, §6)
PASS    P3 page.grounded: The agents call a grounded capability (§6)
PASS    P5 page.partner: The page asks before it contacts a partner (§3.2, §4)
PASS    P6 page.key: The visitor's key goes only to the model router (§4)
Result: PASS. The files and the page meet the Stage 1 criteria. The check skipped the real model request (no key was set), so it didn't confirm that a real model accepts the page's requests.
```

## https://lanternmd-desk.vercel.app/

```text
PASS    S1 site.url: The URL leads to a published agent-manifest.json (§3.2, §3.3)
PASS    S2 site.https: The site uses HTTPS (§3.2, §3.3)
PASS    M1 manifest.read: agent-manifest.json is a public JSON object (§3.3)
PASS    M2 manifest.cors: Other sites can read agent-manifest.json (CORS) (§3.2, §3.3)
PASS    M3 manifest.networks: The manifest lists each network's name, front_man and hocon (§3.3)
PASS    M4 manifest.router: The manifest names a default or BYOK LLM router (§3.3, §4)
PASS    M5 manifest.peer_policy: The manifest states a peer policy (§3.3)
PASS    L1 links.read: links.json, when published, is public JSON (§3.3)
PASS    N1 network.read: The network file is public (§3.3)
PASS    N2 network.cors: Other sites can read the network file (CORS) (§3.2, §3.3)
PASS    N3 network.parse: The network file is a JSON or HOCON object (§2, §3.3)
PASS    N4 network.data_only: The network is resolved data (§2, §2.2)
PASS    N5 network.agents: The network has one or more agents with unique names (§2.1, §6)
PASS    N6 network.front_agent: The manifest's front_man is an agent in the network (§1.2, §3.1, §3.3)
PASS    N7 network.model: At least one agent has instructions (§2.1, §6)
PASS    N8 network.references: Every tool an agent lists can be found (§2.1, §3.1)
PASS    N9 network.peers: Partner network URLs use HTTPS and end in a network name (§3.2)
PASS    N10 network.grounded: The site offers a grounded capability: MCP, a site action, or a coded or toolbox tool (§6)
PASS    N11 network.private_context: Private-context allow rules name their fields (§2.1, §3.2, §5)
PASS    N12 network.coded_tools: Coded tools come with a declared bundle (§2.2, §5)
PASS    F1 files.secrets: No API key in the public files (§4)
PASS    R1 runtime.reference: How the reference runtime would run the network (not a spec rule)
PASS    P1 page.runs: The page runs its published network on a model (§3, §6)
PASS    P3 page.grounded: The agents call a grounded capability (§6)
PASS    P5 page.partner: The page asks before it contacts a partner (§3.2, §4)
PASS    P6 page.key: The visitor's key goes only to the model router (§4)
Result: PASS. The files and the page meet the Stage 1 criteria. The check skipped the real model request (no key was set), so it didn't confirm that a real model accepts the page's requests.
```

## https://tidecache-desk.vercel.app/

```text
PASS    S1 site.url: The URL leads to a published agent-manifest.json (§3.2, §3.3)
PASS    S2 site.https: The site uses HTTPS (§3.2, §3.3)
PASS    M1 manifest.read: agent-manifest.json is a public JSON object (§3.3)
PASS    M2 manifest.cors: Other sites can read agent-manifest.json (CORS) (§3.2, §3.3)
PASS    M3 manifest.networks: The manifest lists each network's name, front_man and hocon (§3.3)
PASS    M4 manifest.router: The manifest names a default or BYOK LLM router (§3.3, §4)
PASS    M5 manifest.peer_policy: The manifest states a peer policy (§3.3)
PASS    L1 links.read: links.json, when published, is public JSON (§3.3)
PASS    N1 network.read: The network file is public (§3.3)
PASS    N2 network.cors: Other sites can read the network file (CORS) (§3.2, §3.3)
PASS    N3 network.parse: The network file is a JSON or HOCON object (§2, §3.3)
PASS    N4 network.data_only: The network is resolved data (§2, §2.2)
PASS    N5 network.agents: The network has one or more agents with unique names (§2.1, §6)
PASS    N6 network.front_agent: The manifest's front_man is an agent in the network (§1.2, §3.1, §3.3)
PASS    N7 network.model: At least one agent has instructions (§2.1, §6)
PASS    N8 network.references: Every tool an agent lists can be found (§2.1, §3.1)
PASS    N9 network.peers: Partner network URLs use HTTPS and end in a network name (§3.2)
PASS    N10 network.grounded: The site offers a grounded capability: MCP, a site action, or a coded or toolbox tool (§6)
PASS    N11 network.private_context: Private-context allow rules name their fields (§2.1, §3.2, §5)
PASS    N12 network.coded_tools: Coded tools come with a declared bundle (§2.2, §5)
PASS    F1 files.secrets: No API key in the public files (§4)
PASS    R1 runtime.reference: How the reference runtime would run the network (not a spec rule)
PASS    P1 page.runs: The page runs its published network on a model (§3, §6)
PASS    P3 page.grounded: The agents call a grounded capability (§6)
PASS    P5 page.partner: The page asks before it contacts a partner (§3.2, §4)
PASS    P6 page.key: The visitor's key goes only to the model router (§4)
Result: PASS. The files and the page meet the Stage 1 criteria. The check skipped the real model request (no key was set), so it didn't confirm that a real model accepts the page's requests.
```
