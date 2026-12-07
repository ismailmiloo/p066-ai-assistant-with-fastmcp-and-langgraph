# Explicit offline fixture profile

Run only from a fresh isolated copy of this package in an owned scratch directory, with the dependencies in requirements.lock already installed. No install, download, daemon registration or model call is performed here. Python 3.14.9 and installed FastMCP 4.1.6, LangGraph 1.2.20, MCP 2.3.0 were exercised. Other environments are unverified.

```sh
python -B offline_profile.py . controls
python -B offline_profile.py . test
python -B offline_profile.py . example
```

An optional final argument selects the already-installed SDK site-packages directory; omit it inside its normal environment. Do not copy personal profiles or credentials. This exact bootstrap was previously qualified and is retained byte-for-byte. The profile deliberately declares IPv6 unavailable to this child before urllib3 imports; this is not a host capability claim. Application network, DNS, subprocess and shell calls are denied, while the standard-library asyncio local wakeup socketpair remains allowed. Eleven denial controls, the actual MCP/LangGraph exchange test and the example must all pass. The native resource supervisor is a separate local control and is not bundled or claimed to protect arbitrary clones. Receipts are generated only in the scratch copy.

THIRD-PARTY-DEPENDENCIES.json records locked installed-distribution license metadata; no dependency wheel or implementation is bundled. Existing upstream notices remain authoritative. Final owner visibility, reuse and per-file rights review are still required.
