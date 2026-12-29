<div align="center">

<h1><img src="waveform.svg" alt="Plugin Catalog" width="100%"></h1>

**Find and install official CrustComP plugins for seismic acquisition, archiving, monitoring, FDSN web services and WIN telemetry.**

**[Browse](#browse)** · **[Install](#install)** · **[Publish](#publish)** · **[Verification](#verification)**

</div>

## Browse

[CrustComP](https://github.com/kroniz-utab/crustcomp) reads [marketplace.toml](marketplace.toml) to resolve plugin versions, release URLs and SHA-256 checksums. Binaries live in the publishers’ GitHub releases.

| Bundle | Plugins | Use it for |
|---|---|---|
| `acquisition` | `seedcrust`, `crustarc`, `crust-watcher` | Collect, archive and monitor waveforms |
| `webservices` | `crust-fdsnws` | Serve FDSN requests |
| `full` | Both bundles above | Run all four [SeedCrust](https://github.com/kroniz-utab/seedcrust) plugins |

**Have WIN stations?** Install [WinCrust](https://github.com/kroniz-utab/wincrust) separately after `seedcrust`. It accepts UDP and MQTT.

## Install

`crustcomp init` registers this catalog as `official`. On older nodes, register it once with `crustcomp marketplace add official https://raw.githubusercontent.com/kroniz-utab/crustcomp-plugins/main`.

```bash
crustcomp marketplace update official
crustcomp plugin search
crustcomp plugin install --bundle acquisition
crustcomp plugin list
```

For a single plugin, use `crustcomp plugin install crustarc@official`. The suffix selects this catalog when more than one lists the same name.

## Publish

Release the archive in your own repository, then follow [CONTRIBUTING.md](CONTRIBUTING.md) to submit a new listing or version by pull request. You can also run an independent catalog with `crustcomp marketplace add <name> <url>`.

## Verification

CI checks the archive checksum and license, installs the plugin and checks its health after startup. Maintainers review new entries. The catalog is unsigned and these checks do not constitute a security audit. Install only software you trust with your account's permissions.

[Apache 2.0](LICENSE) covers the catalog. Each plugin ships its own license.
