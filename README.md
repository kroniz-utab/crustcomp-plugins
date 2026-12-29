# crustcomp-plugins

The official catalog of Plugins for [CrustComP](https://github.com/kroniz-utab/crustcomp). It holds one file, [`marketplace.toml`](marketplace.toml), which lists for each Plugin its version, download address and SHA-256 checksum. The binaries stay in the GitHub releases of each Plugin's own repository.

## Use it

`crustcomp init` registers this catalog as `official`. In a node that was set up before that, add it once:

```bash
crustcomp marketplace add official https://raw.githubusercontent.com/kroniz-utab/crustcomp-plugins/main
```

Then:

```bash
crustcomp marketplace update official
crustcomp plugin search
crustcomp plugin install <plugin>@official
```

## Add or update a Plugin

See [CONTRIBUTING.md](CONTRIBUTING.md). Plugins do not have to be listed here: anyone can publish their own catalog, and users add it with `crustcomp marketplace add <name> <url>`.

## What a listing means

The checks here show that the archive matches its checksum, carries its licence, installs, starts and reports that it is healthy. A maintainer reads each new Plugin before it is accepted. This is not a security audit, and the catalog is not signed: a Plugin runs with the rights of the user that runs CrustComP, so install only what you trust.

## Licence

This catalog is under [Apache-2.0](LICENSE). Each Plugin has its own licence, inside its archive.
