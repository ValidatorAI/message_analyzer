# message_analyzer — Hermes profile distribution

Generated 2026-11-16T16:22:02+03:30 from /home/siavash/.hermes/profiles/message_analyzer by to-profile-dist.sh.

Install on any machine:
    hermes profile install <this-repo-git-url>
    cp ~/.hermes/profiles/message_analyzer/.env.EXAMPLE ~/.hermes/profiles/message_analyzer/.env   # fill keys, chmod 600
    hermes -p message_analyzer chat -Q -q "reply with exactly: PROFILE-OK"

Iterate: edit the files here, bump version in distribution.yaml, push; then on each machine:
    hermes profile update message_analyzer
User data (memories, sessions, .env, auth) is never overwritten by updates;
config.yaml is preserved unless --force-config.
