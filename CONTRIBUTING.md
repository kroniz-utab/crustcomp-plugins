# Add or update a Plugin

## A new Plugin

1. **Create it.** `crustcomp plugin new my-plugin` makes a project that builds. The Plugin contract is `plugin.toml` plus an answer to `Health` on the control socket. Any language works; the Rust SDK is [`crustcomp-sdk`](https://crates.io/crates/crustcomp-sdk).
2. **Release it from your own public repository.** Build a static Linux `x86_64` binary, pack it with `crustcomp plugin pack` and attach the `.tar.zst` file to a GitHub release with the tag `v<version>`. The archive needs a `LICENSE`, and `THIRD-PARTY-LICENSES.txt` for the libraries linked into the binary.
3. **Open a pull request here** that adds one entry to `marketplace.toml`:

   ```toml
   [[plugins]]
   name = "my-plugin"
   version = "0.1.0"
   description = "One line that says what it does"
   archive = "https://github.com/<owner>/<repo>/releases/download/v0.1.0/my-plugin-0.1.0.tar.zst"
   sha256 = "<output of sha256sum>"
   crustcomp_api = "^0.1.0"
   ipc_proto = "1.0"
   os = "linux"
   arch = "x86_64"
   dependencies = []
   ```

   Every field must match the `plugin.toml` in the archive. Say in the pull request what the Plugin does, which ports and files it uses, and who maintains it.
4. CI checks the catalog, and a maintainer reviews the Plugin.

A new Plugin must start and be healthy with its default configuration, without needing a network service or hardware: it waits until it is configured.

## A new version

Publish the release first. Then open a pull request that changes `version`, `archive` and `sha256`. Users get it after the merge with `crustcomp marketplace update` and `crustcomp plugin upgrade <plugin>@official`.

Never replace the file of a published release: the checksum no longer matches and installs fail. Publish a new version instead.

## Bundles

`[bundles]` names a set of Plugins that are installed together. Open an issue before you add one.

## Run the checks

You need `crustcomp`, `curl` and Python 3.11 or later:

```bash
python3 -I scripts/check.py
```

It installs and starts every Plugin of the catalog in a temporary folder, on their default ports, so stop a node that runs on the same machine first.
