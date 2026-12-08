# Git workflow for EvoDeck HA

This repository is one half of the EvoDeck project. The other half is
`evodesk` (Gitea). Both are edited from different machines, so **every finished
change is committed and pushed to `origin/main` immediately**. Do not leave
work only on the local machine.

## Before work

```sh
git fetch origin
git pull --rebase --autostash origin main
```

## After each logical block

```sh
git add -A
git commit -m "feat(ha): short description"
git pull --rebase --autostash origin main
git push origin HEAD:main
```

If the push is rejected: `git pull --rebase --autostash origin main`, resolve
conflicts keeping both useful sides, re-run checks, then push again.

## Rules

- Never force-push or rewrite published history on `main`.
- Never commit secrets, tokens, `.env` files or runtime state.
- Do not leave uncommitted changes at the end of a task; report the commit hash.
- Resolve conflicts manually; do not discard someone else's work.
- One commit = one topic; mention how it was verified.
