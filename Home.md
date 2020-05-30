Welcome to the dis wiki!

## Local wiki
It's fine to edit the wiki locally instead that from the web interface. In order
to do this just clone it's repo (it's separate from the code one).
For example for this repo just do:
```shell
git clone git@github.com:N3PDF/dis.wiki.git
```
Awesome!

## Sidebar commit hook
In order to be sure that the sidebar is always compiled add a pre-commit hook to
the `.git` repo running the following commands in repo root:

```shell
echo '#!/bin/sh\npython3 sidebar.py' > pre-commit
chmod 775 pre-commit
mv pre-commit .git/hooks/
```

