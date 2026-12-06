# Giky API planning skills for Deep Agents

Load 20 existing [Giky API](https://gikyapi.com/) planning skills into a project-owned Deep Agents skills source. The pack covers image and video briefs such as ecommerce listing variants, product reveal clips, paid social placements and landing-page heroes.

In your own harness, point a virtual FilesystemBackend at a working directory containing the included skills folder. Configure SkillsMiddleware with the /skills/ source. Put a second, trusted team-reviewed overlay after the shared source when you need to replace an instruction for one workflow. SkillsMiddleware keeps the last entry with the same name. Keep the overlay paths under the virtual working directory and only distribute approved instructions.

    python -m pip install -r requirements.txt
    python verify.py

The offline example checks discovery, file digests, cached metadata and a synthetic overlay that changes one instruction while keeping the other nineteen intact. It does not create an agent session, invoke a model, set up a server, authenticate or generate images and video. If the workflow needs a current public model price, use the documented [Giky API catalog and MCP guide](https://gikyapi.com/docs/mcp/). Media generation consumes prepaid credits and needs explicit operator approval.
